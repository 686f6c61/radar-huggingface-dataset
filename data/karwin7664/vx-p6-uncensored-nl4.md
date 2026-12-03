# karwin7664/VX-P6-Uncensored-NL4

## Resumen

VX-P6-Uncensored-NL4 es una cuantizacion de 4 bits no lineal del modelo Qwen3.8-Flash-Next-Uncensored (familia `qwen4exp`), publicada por el usuario karwin7664 bajo el paraguas del motor de inferencia VoltaXceed. Se trata de un modelo de arquitectura MoE con 176.943.899.520 parametros totales (segun los safetensors del repositorio base), distribuido en formato GGUF shardeado y optimizado para ejecutarse en hardware Volta (V100) mediante un esquema de cuantizacion propietario denominado `NL4_16`.

La relevancia de esta ficha no reside tanto en el modelo base como en el formato de compresion: combina un codebook no lineal de 16 niveles para las proyecciones `gate`/`up` con `IQ4_NL` para `down`, alcanzando 4,36 bits por peso y reduciendo el peso en GPU a 71,26 GB mas 28,80 GB de PLE residentes en RAM. Esto permite servir un modelo de casi 177.000 millones de parametros en un nodo de 5 GPU V100 de 16 GB (80 GB totales), algo que con cuantizaciones estandar requeriria bastante mas memoria.

El modelo esta pensado para despliegues de inferencia de texto en ingles, coreano y chino, con soporte de decodificacion especulativa mediante el drafter `mtp.vxd`. Su principal limitacion practica es que los pesos `NL4_*` solo los decodifica VoltaXceed, no `llama.cpp` estandar, lo que condiciona por completo su adopcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia `qwen4exp`), con decodificacion especulativa MTP |
| Parametros totales | 176.943.899.520 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32K verificado en prefill (S4); contexto maximo declarado no disponible |
| Tipos de cuantizacion | `NL4_16` no lineal 4 bits (gate/up) + `IQ4_NL` (down); 4,36 bpw global |
| Idiomas soportados | en, ko, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF shardeado (5 shards, ~71,26 GB GPU) + PLE `IQ4_NL` residente en RAM (28,80 GB) + drafter `mtp.vxd` |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia `qwen4exp` (Qwen3.8-Flash-Next), del que no se detallan en la informacion disponible el numero de expertos, el ratio de activacion ni la composicion exacta del dataset de preentrenamiento. La model card si menciona que la variante Uncensored parte de un proceso de ajuste que elimina restricciones de rechazo, y que la cuantizacion se calibro sobre 300.000 tokens del corpus Uncensored.

La innovacion tecnica central es el esquema `NL4_16`: en lugar de una cuantizacion lineal por bloques, las proyecciones `gate` y `up` usan un codebook no lineal de 16 niveles empaquetado en formato L4 y decodificado de forma nativa por VoltaXceed, incluyendo un kernel especifico de desempaquetado compartido para prefill MoE en `sm_70`. Las proyecciones `down` se mantienen en `IQ4_NL`. Ademas, el modelo incorpora decodificacion especulativa mediante un drafter MTP (`mtp.vxd`) que acelera la generacion. La cuantizacion se realizo desde cero sobre los pesos `Q8_0` del modelo Uncensored, no sobre una cuantizacion intermedia.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, coreano y chino.
- Razonamiento de proposito general y respuesta a instrucciones, heredado del modelo base Qwen3.8-Flash-Next.
- Generacion de codigo y matematicas (capacidad inferida del modelo base; no se aportan benchmarks en la informacion disponible).
- Modo "uncensored": menor tasa de rechazos ante peticiones que el modelo base rechazaria.
- Decodificacion especulativa con drafter MTP integrado para reducir latencia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Inferencia de un MoE de ~177.000 millones de parametros en un nodo de 5 GPU V100 de 16 GB: el formato `NL4_16` reduce el peso en GPU a 71,26 GB, lo que permite servir el modelo con `--stages auto` (pipeline parallelism de 5 etapas) sin misses de VRAM.
- Prefill de contextos largos en produccion: con 2.162 tok/s a 4K, 3.526 tok/s a 16K y 3.680 tok/s a 32K en S4, es adecuado para tareas de resumen de documentos largos o analisis de conversaciones extensas donde el coste de prefill domina.
- Generacion conversacional de baja latencia: con 173,58 tok/s de decodificacion en PP-5 y el drafter `mtp.vxd`, encaja en asistentes de chat o atencion al cliente donde se requiere streaming fluido.
- Despliegue de modelos sin filtros de rechazo para investigacion: la variante Uncensored permite estudiar comportamiento del modelo en dominios donde el base rechazaria la peticion, util en evaluacion de seguridad y robustez.
- Servicio de API compatible con endpoints: la model card etiqueta el modelo como `endpoints_compatible` y ofrece `vx serve` con host y puerto, lo que facilita montar un endpoint HTTP sobre el modelo cuantizado.
- Aplicaciones multilingues en coreano y chino: el modelo declara soporte nativo de ko y zh, adecuado para pipelines de traduccion o generacion de contenido en esos idiomas.
- Reutilizacion de hardware Volta legacy: permite dar uso a clusters de V100 que de otro modo no podrian alojar modelos de este tamano, gracias a los kernels `sm_70` de VoltaXceed.

## Benchmarks y rendimiento

Resultados medidos por el autor en 5x V100-SXM2-16GB a 1.053 MHz (80 GB, 1 PIX x8 + 4 NVLink, 0 misses, 0 mismatches):

| Hardware y modo | VRAM misses | Decodificacion (#120, 512t, + mtp.vxd) | Prefill S4 4K / 16K / 32K |
|---|---:|---:|---:|
| 5x V100-16GB, `--stages auto` (PP-5) | 0 | 173,58 tok/s (+7,7 vs T4 PP-5) | 2.162,4 / 3.526,0 / 3.680,2 tok/s (8,91 s a 32K) |
| 5x V100-16GB, `--parallel hybrid --split 10` (PIX 1+4) | 0 | 164,59 tok/s | no aplica (usar `--stages auto` para prefill S4) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 80 GB en GPU (5 shards de ~71,26 GB) mas 28,80 GB de PLE en RAM del sistema.
- GPU recomendadas: 5x NVIDIA V100-SXM2-16GB con NVLink (configuracion verificada). No se documentan otras GPU en la informacion disponible.
- Cabe en consumer GPU: no. El tier minimo de la familia es de 48 GB (variante NL3-XXS), y esta variante requiere 80 GB en GPU.
- Opciones de despliegue: exclusivamente VoltaXceed >= v0.1.3 (`vx chat`, `vx serve`). `llama.cpp` estandar no soporta los tipos `NL4_*`; para ello existe la variante `VX-P6-Uncensored-T4-IQ4XS-IQ4NL`.
- Latencia y throughput: 173,58 tok/s de decodificacion en PP-5 y 164,59 tok/s en hybrid 1+4; prefill de 3.680,2 tok/s a 32K (8,91 s).
- Verificacion de integridad: el autor incluye `SHA256SUMS.txt` para validar los shards antes de cargar.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | VRAM GPU | Decodificacion | Licencia | Compatibilidad |
|---|---|---|---|---|---|---|
| VX-P6-Uncensored-NL4 | ~177B (MoE) | `NL4_16` + `IQ4_NL`, 4,36 bpw | 71,26 GB + 28,8 GB PLE | 173,58 tok/s (5x V100, PP-5) | Apache-2.0 | Solo VoltaXceed |
| VX-P6-Uncensored-T4-IQ4XS-IQ4NL | ~177B (MoE) | GGUF estandar 4 bits | ~70,6 GB + 28,8 GB PLE | 183,22 tok/s (5x hybrid 1+4) | Apache-2.0 | `llama.cpp` estandar |
| VX-P6-Uncensored-NL3-CNY256 | ~177B (MoE) | `NL3` 3,55 bpw | 55,5 GB + 28,8 GB PLE | 297,48 / 315,47 tok/s | Apache-2.0 | Solo VoltaXceed |
| VX-P6-Uncensored-NL3-XXS | ~177B (MoE) | `NL3` 2,96 bpw | 46,5 GB + 28,8 GB PLE | 187,24 tok/s (3x) / 272,70 tok/s (4x) | Apache-2.0 | Solo VoltaXceed |

La variante NL4 ofrece mayor fidelidad de pesos que las NL3 a costa de mas VRAM y menor throughput; frente a la T4 estandar, la NL4 decodifica algo mas lento en PP-5 pero logra prefill S4 a 32K, que la T4 no documenta.

## Limitaciones y advertencias

- Dependencia total de VoltaXceed: los pesos `NL4_*` no se pueden cargar en `llama.cpp` ni en la mayoria de runtimes estandar, lo que limita la portabilidad y crea riesgo de vendor lock-in.
- Al ser una variante "uncensored", el modelo puede producir contenido que el base rechazaria; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de calidad publicados en la informacion disponible.
- Idiomas limitados a en, ko y zh; no se declara soporte de castellano.
- El contexto maximo real no se especifica; solo hay mediciones verificadas hasta 32K en prefill.
- La VRAM total requerida (80 GB en GPU mas 28,8 GB en RAM) excluye cualquier GPU de consumo.
- El repositorio tiene 317 descargas y 0 likes, con fecha de creacion de 2026-11-30; es un artefacto reciente y con poca validacion externa.
- Aunque la licencia es Apache-2.0, conviene verificar las obligaciones de atribucion del modelo base Qwen3.8-Flash-Next antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Variante Uncensored de referencia: https://huggingface.co/orcarouter/Qwen3.8-Flash-Next-Uncensored
- GGUF de referencia (mradermacher): https://huggingface.co/mradermacher/Qwen3.8-Flash-Next-Uncensored-GGUF
- Motor de inferencia VoltaXceed: https://github.com/wjsghk7664/VoltaXceed
- Variante 4 bits compatible con llama.cpp: https://huggingface.co/karwin7664/VX-P6-Uncensored-T4-IQ4XS-IQ4NL
- Variante compacta 48 GB: https://huggingface.co/karwin7664/VX-P6-NL3-XXS
- Variante compacta Uncensored 48 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-XXS
- Variante flagship 64 GB: https://huggingface.co/karwin7664/VX-P6-NL3-CNY256
- Variante flagship Uncensored 64 GB: https://huggingface.co/karwin7664/VX-P6-Uncensored-NL3-CNY256
- Variante 96-128 GB Q5: https://huggingface.co/karwin7664/VX-P6-Uncensored-T5-Q5K-Q51
- Variante 96-128 GB Q6: https://huggingface.co/karwin7664/VX-P6-Uncensored-T6-Q6K-Q80
- Variante 8 bits: https://huggingface.co/karwin7664/VX-P6-Uncensored-Q8_0
- Drafter coreano DFlash2: https://huggingface.co/karwin7664/vx-p6-ko-dflash2-gen3
