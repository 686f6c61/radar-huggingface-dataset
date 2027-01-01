# karwin7664/vx-p6-ko-dmtp-b16

## Resumen

`vx-p6-ko-dmtp-b16` es un modelo borrador (drafter) especializado en decodificacion especulativa paralela, desarrollado por el usuario `karwin7664` dentro del ecosistema de motores de inferencia Xceed (CUDAXceed, AmpereXceed y derivados). Se trata de un drafter DMTP (Diffusion-MTP) con condicionamiento `T1` y `block_size = 16`, disenado de forma especifica para acelerar la generacion del modelo base Qwen3.8-Flash-Next, un MoE de 125,7 mil millones de parametros. Con 616 millones de parametros totales y un tamano de repositorio de 1,2 GB, no es un generador de texto autonomo, sino un componente de inferencia que propone continuaciones en bloque que el modelo objetivo verifica en paralelo.

El modelo resuelve un problema concreto de rendimiento: la decodificacion autoregresiva convencional desperdicia capacidad de calculo en GPUs modernas. Al proponer 16 tokens simultaneos a partir de una condicion `T1` derivada del propio MTP del modelo objetivo, permite que el modelo grande verifique el bloque completo en una sola pasada, incrementando el throughput efectivo en escenarios de generacion de texto bilingue coreano-ingles. Incluye vocabularios compactos de 128K y 64K entradas para seleccion automatica de cabeza de salida.

Su relevancia practica reside en que se integra con los motores Xceed (que cubren desde Volta/Turing hasta Blackwell) y con los cuantizados `VX-P6-Uncensored-FITQ-*` de 2,2 a 5,1 bits por peso, permitiendo desplegar un modelo de 125,7B en ensamblajes de GPU modestos sin renunciar a latencia baja.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 5 capas, drafter DMTP con condicionamiento `T1` (difusion paralela especulativa, `block_size = 16`) |
| Parametros totales | 616.177.920 |
| Parametros activos | no disponible (el documento no declara estructura MoE para el drafter) |
| Longitud de contexto | no disponible de forma explicita; depende de la ventana del modelo objetivo (14 posiciones MASK dentro del bloque propuesto) |
| Tipos de cuantizacion | no disponible para el drafter; el ecosistema lo combina con target en FITQ 2,2 a 5,1 bits por peso |
| Idiomas soportados | coreano (`ko`) e ingles (`en`) |
| Licencia | `other` / `qwen-community-1.0` |
| Formato de pesos | safetensors (84 tensores en BF16); tensiones asociadas `mtp.vxd` en el flujo de despliegue |

Dimensiones internas declaradas: `H = 2560`, `intermediate = 7680`, 32 cabezas de atencion, 8 cabezas KV, `target_layer_ids = [5, 15, 25, 35, 45]`, cadena de bloque `A`, `T1`, `14 × MASK`.

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa basado en diffusion-MTP. Toma la propuesta `T1` generada por la pasada 0 del `mtp.vxd` del modelo objetivo (Qwen3.8-Flash-Next) y los estados ocultos `h_MTP`, y los fusiona mediante un `mtp_prefix_conditioner` para emitir en paralelo las posiciones `T2..T15` de un bloque de 16 tokens, con 14 posiciones enmascaradas. Se trata, por tanto, de una arquitectura de cinco capas con atencion completa en las dimensiones indicadas y sin mecanismos hibrudos SSM ni atencion lineal documentados en la model card.

El proceso de obtencion se describe como "custom-distilled", es decir, destilado por el autor a partir de Qwen3.8-Flash-Next (125,7B MoE) con supervision de las capas objetivo `[5, 15, 25, 35, 45]`. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni el uso de RLHF o DPO. Incluye dos ficheros de vocabulario (`qwen38fn_enko_vocab128k_ids.txt` de 128K y `vocab64k_ko_en.txt` de 64K) para seleccion automatica de cabeza compacta. Esta version `b16` amplia la anterior `vx-p6-ko-dmtp` de `block_size = 8` a `block_size = 16`.

## Capacidades

- No es un modelo generador autonomo: su funcion es proponer continuaciones paralelas de 16 tokens para el modelo objetivo Qwen3.8-Flash-Next.
- Condicionamiento `T1` sobre las propuestas del MTP nativo del modelo destino y fusion de estados ocultos `h_MTP`.
- Decodificacion especulativa paralela con `block_size = 16`, lo que reduce el numero de pasadas secuenciales frente al drafter `B = 8` anterior.
- Soporte bilingue coreano-ingles con dos cabezas de salida compactas (64K y 128K) intercambiables.
- Integracion con motores Xceed: CUDAXceed, AmpereXceed, VoltaXceed, TuringXceed, AdaXceed, HopperXceed y BlackwellXceed, con soporte de co-localizacion same-GPU sin copia, GPU auxiliar dedicada, TP/EP sobre NVLink y Auto-TP sobre PCIe puro.
- Asociado a cuantizaciones FITQ de 2,2 a 5,1 bpw del modelo objetivo.
- No se declaran capacidades de tool calling, agentes, vision, audio, math ni razonamiento multi-paso, ya que el modelo no genera respuestas finales.

## Casos de uso

- Servicio de chat en produccion sobre Qwen3.8-Flash-Next: acoplar el drafter al target cuantizado en 4,2 bpw permite reducir el numero de pasadas de decodificacion por token, aumentando el throughput por GPU en despliegues con carga concurrente.
- Generacion de codigo en pipelines de integracion continua: el drafter no decide la salida, pero acelera la verificacion y generacion de fragmentos largos cuando el modelo objetivo escribe codigo, donde los bloque especulativos suelen aceptarse masivamente.
- Asistente bilingue coreano-ingles: la seleccion automatica de vocabulario 64K o 128K se adapta a la mezcla idiomatica de la conversacion sin recargar el target.
- Despliegue en GPU de gama media: combinado con el target en FITQ 2,2 a 5,1 bpw y el Auto-TP sobre PCIe de AmpereXceed, permite servir un modelo de 125,7B en configuraciones multi-GPU sin NVLink.
- Inferencia en servidores heredados (V100, T4, 2080 Ti): las bifurcaciones VoltaXceed y TuringXceed del ecosistema posibilitan el uso del drafter en GPUs que no soportan BF16 nativo, mediante ejecucion portable.
- Investigacion en decodificacion especulativa: el modelo sirve como caso de estudio reproductible de diffusion-MTP con condicionamiento `T1` y bloques de 16, permitiendo comparar tasas de aceptacion entre `B = 8` y `B = 16`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona solo "High-Acceptance Bilingual EN+KO & Sampling Throughput" sin cifras concretas, y remite a la seccion de discusiones del repositorio CUDAXceed para benchmarks. No se ofrecen tasas de aceptacion, tokens por segundo ni metricas de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM del drafter: aproximadamente 1,23 GB en BF16 (84 tensores, 616M parametros). En cuantizacion de 8 bits se situa en torno a 600-700 MB; en 4 bits, por debajo de 400 MB, aunque la model card no documenta versiones cuantizadas del propio drafter.
- VRAM total del sistema: dominada por el modelo objetivo Qwen3.8-Flash-Next. Los cuantizados referenciados `VX-P6-Uncensored-FITQ-2.2bpw` a `5.1bpw` implican aproximadamente 35 GB (2,2 bpw) hasta 80 GB (5,1 bpw) solo para el target, mas unos cuantos GB de cache KV.
- GPU recomendadas: H100/H200 o B200 para el target en cuantizacion alta; A100 80 GB para cuantizaciones medias; configuraciones multi-GPU con V100, T4, 2080 Ti o RTX 30/40 para cuantizaciones bajas mediante los forks VoltaXceed, TuringXceed, AmpereXceed y AdaXceed.
- Cabe en GPU de consumo: si, el drafter por si solo cabe en cualquier GPU con 2 GB libres; el conjunto target + drafter cabe en consumer de gama alta (RTX 4090/5090) solo en cuantizaciones FITQ de 2,2 a 3 bpw y con un solo usuario.
- Opciones de despliegue: motores Xceed (`vx serve` con `VX_DFLASH2_MODEL` y `--drafter`), CUDAXceed como hub unificado, AmpereXceed v0.3.0+ como fork objetivo, y variantes arquitectonicas del mismo ecosistema. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en cifras; la model card alude a mejoras de throughput por muestreo y tasa de aceptacion alta, sin valores numericos.
- Modos de despliegue adicionales: co-localizacion same-GPU con copia cero, GPU auxiliar dedicada, tensor/pipeline paralelo sobre NVLink y Auto-TP sobre PCIe puro con AmpereXceed v0.3.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vx-p6-ko-dmtp-b16` | 616M | dependiente del target | Drafter especulativo DMTP `B = 16`, ko+en | qwen-community-1.0 (`other`) | Hugging Face (447 descargas, 0 likes) |
| `vx-p6-ko-dmtp` | no disponible | dependiente del target | Drafter DMTP `B = 8`, ko+en | no disponible | Hugging Face, referenciado como predecesor |
| Borradores especulativos estandar del ecosistema open source | tipicamente 60M-1B | dependiente del target | Drafters autoregresivos para modelos de 7B-70B | variable | amplia disponibilidad |

No se dispone de cifras publicadas para comparar tasas de aceptacion, throughput ni calidad entre `vx-p6-ko-dmtp-b16`, su predecesor `vx-p6-ko-dmtp` y otros drafters open source. La comparativa se limita a estructura y disponibilidad. Para datos numericos, la model card apunta a las discusiones del repositorio CUDAXceed.

## Limitaciones y advertencias

- No es un modelo autonomo: no puede generar texto sin un modelo objetivo incompatible o sin el motor de inferencia Xceed. Cualquier intento de usarlo como generador independiente producira salidas incoherentes.
- Dependencia de ejecucion: la model card documenta exclusivamente compatibilidad con motores Xceed; no se declara funcionamiento en llama.cpp, vLLM, TGI ni Ollama.
- Licencia `other` con nombre `qwen-community-1.0`: se debe consultar el fichero `LICENSE` del repositorio antes de cualquier uso comercial, ya que no es una licencia permisiva estandar y hereda condiciones del modelo base Qwen3.8-Flash-Next.
- Cobertura idiomatica limitada a coreano e ingles: no se garantiza calidad ni tasa de aceptacion en espanol u otros idiomas.
- Sesgos y alucinaciones: no se documenta evaluacion de sesgos ni de alucinacion. Al tratarse de un drafter, los errores de propuesta los detecta el target, pero una tasa de aceptacion baja degrada el rendimiento en lugar de solo la calidad.
- Modelo en estado de investigacion: 0 likes y 447 descargas; creado en diciembre de 2026 y actualizado el 30 de diciembre de 2026. Sin evaluacion externa publicada.
- Requiere un fichero `mtp.vxd` del target y el binario del motor especifico, lo que anade dependencias de despliegue no estandar.
- La model card incluye enlaces de afiliado a proveedores de GPU (Vast.ai, RunPod) y avisos de patrocinio; conviene separar esa capa comercial de la informacion tecnica al tomar decisiones de adopcion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/vx-p6-ko-dmtp-b16
- Hub de motores CUDAXceed: https://github.com/wjsghk7664/CUDAXceed
- Simulador y configuracion de GPU interactiva: https://wjsghk7664.github.io/CUDAXceed/
- Discusiones y benchmarks: https://github.com/wjsghk7664/CUDAXceed/discussions
- Perfil en X: https://x.com/CudaXceed
- Patrocinio del proyecto: https://github.com/sponsors/wjsghk7664
- Repositorio de plantillas cloud: https://github.com/wjsghk7664/cudaxceed-cloud
- Fork AmpereXceed: https://github.com/wjsghk7664/AmpereXceed
- Fork VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Fork TuringXceed: https://github.com/wjsghk7664/TuringXceed
- Fork AdaXceed: https://github.com/wjsghk7664/AdaXceed
- Fork HopperXceed: https://github.com/wjsghk7664/HopperXceed
- Fork BlackwellXceed: https://github.com/wjsghk7664/BlackwellXceed
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Predecesor: https://huggingface.co/karwin7664/vx-p6-ko-dmtp
