# fdehay/Step-3.7-Flash-Basalt

## Resumen

Step-3.7-Flash-Basalt es un paquete de cuantizaciones en formato Basalt del modelo Step-3.7-Flash de StepFun, preparado por el usuario independiente fdehay. No se trata de un modelo entrenado desde cero, sino de una conversión y empaquetado de los GGUF oficiales de StepFun y de las mezclas UD de Unsloth a un contenedor propietario denominado Basalt, pensado para el motor de inferencia homónimo. El modelo base es un transformer de mezcla de expertos (MoE) con 45 capas, 288 expertos enrutados (8 activos por token más un experto compartido) y una longitud de contexto entrenada de 262.144 tokens.

La relevancia de este repositorio es fundamentalmente práctica: ofrece alternativas cuantizadas (Q3_K_M, Q4_K_S, UD-Q4_K_XL y UD-Q2_K_XL) con evaluaciones de calidad frente al modelo BF16 de referencia, lo que permite a desarrolladores decidir qué nivel de compresión usar en función del equilibrio calidad/velocidad. El autor documenta métricas de divergencia KL, perplejidad y throughput en hardware consumer (RTX 5070 Ti y RTX 5060 Ti), algo poco habitual en repositorios de cuantización.

El proyecto es un trabajo en curso: el motor Basalt, el conversor y el soporte del modelo viven en una rama (`step35`) del fork personal del autor, y varias capacidades del modelo base (decodificación especulativa MTP, entrada de imagen vía Step3VL) están presentes en los paquetes pero no se ejecutan todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (45 capas: 12 de atención completa y 33 de ventana deslizante) |
| Parametros totales | no disponible (repo de 431,5 GB; el modelo base no publica el dato en esta ficha) |
| Parametros activos | 8 expertos enrutados de 288 más 1 experto compartido por token |
| Longitud de contexto | 262.144 tokens entrenados; el autor valida 131.072 y 196.608 en prefill |
| Tipos de cuantizacion | Q3_K_M, Q4_K_S, UD-Q4_K_XL, UD-Q2_K_XL (blobs K-quant nativos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (contenedor propio con secciones GGUF; no es safetensors ni GGUF estándar) |

## Arquitectura y entrenamiento

El modelo base Step-3.7-Flash es un transformer MoE con 45 capas, de las cuales 12 usan atención completa y 33 usan atención de ventana deslizante (sliding-window attention). El componente MoE consta de 288 expertos enrutados, de los que se activan 8 por token, más un experto compartido. La ventana de contexto entrenada es de 262.144 tokens. El repositorio incluye además dos sidecars del modelo original: MTP/NextN (para decodificación especulativa) y Step3VL (codificador visual), empaquetados como secciones GGUF completas pero no ejecutadas por el motor Basalt en su estado actual.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del repositorio se centra en el proceso de cuantización y no en el entrenamiento del modelo base. La innovación técnica destacable de este repositorio es el propio formato Basalt y el motor asociado: mantiene los blobs K-quant nativos de los expertos enrutados en RAM del host con una política LRU de VRAM, permite calcular los fallos de decodificación en el pool de CPU en lugar de copiarlos por PCIe, y usa prefill troceado/agrupado en bloques de 6.144 tokens para amortizar la entrega de expertos.

## Capacidades

- Generación de texto y razonamiento, con controles de razonamiento en el renderizador ChatML de Basalt.
- Tool calling con streaming (llamadas a funciones en flujo).
- Modo de razonamiento (reasoning) configurable mediante el renderizador ChatML.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión: el paquete incluye el sidecar Step3VL, pero el motor no ejecuta entrada de imagen actualmente.
- Decodificación especulativa MTP/NextN: presente en el paquete, no ejecutada (parser hecho, falta el forward del draft y la verificación con rollback).
- Razonamiento multi-paso y uso como agente: soportado a través del tool calling y el modo de razonamiento, aunque sin garantías documentadas de comportamiento agéntico.

## Casos de uso

- Despliegue en hardware consumer de gama alta: el pack Q3_K_M (101,7 GB) está diseñado para ejecutarse en una única tarjeta Blackwell (sm_120) o en un split de dos tarjetas, lo que permite servir un MoE de gran tamaño en estaciones de trabajo con RTX 5070 Ti y RTX 5060 Ti.
- Evaluación de compromiso calidad/velocidad: los datos de bake-off (PPL ratio 1,050 para Q4_K_S frente a 1,217 para Q3_K_M) permiten elegir el pack adecuado según si prima la fidelidad al BF16 o el throughput (24,9 frente a 32,4 tok/s en decodificación).
- Procesamiento de documentos largos: con contexto validado de 131.072 a 196.608 tokens en prefill (72,0 y 57,2 tok/s respectivamente), el modelo puede ingerir libros completos, expedientes o bases de código extensas en una sola pasada.
- Asistentes con tool calling en producción: el renderizador ChatML con streaming de llamadas a funciones permite integrar el modelo en pipelines que consultan APIs externas, bases de datos o servicios internos.
- Investigación sobre cuantización: el repositorio incluye el script `ppl_gate.py`, el fichero de referencia KLD (`step35-bf16-base.kld`) y los intervalos de bootstrap, lo que facilita reproducir la puerta de calidad y comparar nuevas cuantizaciones.
- Servicio de razonamiento por lotes: el prefill troceado en bloques de 6.144 tokens y el pool de CPU para expertos permiten procesar lotes grandes en configuraciones con VRAM limitada, calculando los expertos ausentes en CPU en lugar de moverlos por PCIe.
- Experimentación con decodificación especulativa: el sidecar MTP está empaquetado y el parser implementado, por lo que sirve de base para probar decodificación especulativa cuando el autor complete el draft forward.

## Benchmarks y rendimiento

Puerta de calidad sobre wikitext (20 chunks de 512 tokens, KLD frente al BF16 base, decodificación):

| Pack | PPL ratio | KLD medio | Top-1 | Decode (tok/s) | Prefill pp16384 (tok/s) |
|---|---:|---:|---:|---:|---:|
| Q4_K_S (oficial) | 1,050 | 0,062 | 95,2% | 24,9 | 99,6 |
| Q3_K_M (oficial) | 1,217 | 0,229 | 87,1% | 32,4 | 124,3 |
| UD-Q2_K_XL (Unsloth) | 1,777 | 0,587 | 78,4% | 33,0 | 170,8 |

Calidad detallada de Q3_K_M frente a BF16 (wikitext-2, 100 chunks de 512 tokens, 25.500 filas puntuadas, RTX 5070 Ti a 300 W):

| Métrica | Valor |
|---|---:|
| PPL | 2,0004 +/- 0,0184 |
| PPL base BF16 | 1,6432 +/- 0,0129 |
| PPL ratio | 1,2174, IC 95% bootstrap [1,1974; 1,2387] |
| KLD medio (base a pack) | 0,22872, IC 95% [0,21224; 0,24523] |
| KLD mediana / p99 / máx | 0,02205 / 2,4961 / 10,4256 |
| Mismo top-1 | 87,10%, IC 95% [86,16%; 88,02%] |
| Cambio absoluto medio del log-prob del top-1 base | 0,28826 |

Rendimiento de contexto: prefill de 131.072 tokens a 72,0 tok/s y de 196.608 tokens a 57,2 tok/s con KV en fp16; las 12 capas de atención completa ocupan unos 48 KB/token de KV y las capas SWA mantienen un anillo de 512.

## Requisitos de hardware

- VRAM estimada: los packs ocupan entre 73,7 GB (UD-Q2_K_XL) y 130,1 GB (UD-Q4_K_XL) en disco; el motor mantiene en VRAM los pesos densos, la caché KV y una ventana LRU de expertos, con la sección de expertos enrutados (84 GiB en Q3_K_M) en RAM del host.
- GPU recomendadas: una tarjeta Blackwell (sm_120), como RTX 5070 Ti o RTX 5060 Ti, o un split de dos tarjetas con `--gpu 0,1 --gpu-mode split`. No hay modo peer/tensor para este modelo.
- Cabe en GPU consumer: sí, en configuraciones de una o dos tarjetas Blackwell con suficiente RAM de sistema para alojar los expertos.
- Opciones de despliegue: motor Basalt (`basalt serve`), con descarga vía `hf download`. El autor menciona también un fork de llama.cpp (`step3.7`, commit `8f34864`) usado para generar la referencia BF16. No se documentan vLLM, TGI, Ollama ni llama.cpp estándar para este formato.
- Latencia y throughput: 24,9 a 33,0 tok/s en decodificación y 99,6 a 170,8 tok/s en prefill pp16384, medidos en RTX 5070 Ti a 300 W más RTX 5060 Ti a 180 W con reparto `--gpu-share 2,1`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Step-3.7-Flash-Basalt (Q3_K_M) | MoE, 288 expertos (8 activos) | 262.144 | Apache 2.0 | Basalt | Hugging Face, motor en fork de GitHub |
| Step-3.7-Flash (base, BF16) | MoE, 288 expertos (8 activos) | 262.144 | Apache 2.0 | GGUF (9 shards) | Hugging Face (stepfun-ai) |
| Step-3.7-Flash Q3_K_M oficial | MoE, 288 expertos (8 activos) | 262.144 | Apache 2.0 | GGUF | Hugging Face (StepFun) |
| Step-3.7-Flash UD-Q2_K_XL (Unsloth) | MoE, 288 expertos (8 activos) | 262.144 | Apache 2.0 | GGUF | Hugging Face (Unsloth) |

## Limitaciones y advertencias

- El motor Basalt es un trabajo en curso alojado en una rama personal (`step35`) del fork del autor; no hay compromiso de que se integre en un PR ni de estabilidad de API.
- La decodificación especulativa MTP/NextN y la entrada de imagen (Step3VL) están empaquetadas pero no se ejecutan: no hay ganancia de velocidad por draft ni capacidades de visión reales.
- La calidad de Q3_K_M se desvía del BF16 (PPL ratio 1,217, top-1 del 87,1%); el pack UD-Q2_K_XL está explícitamente rechazado por colapso de calidad (PPL ratio 1,777).
- No hay modo peer/tensor para este modelo: el despliegue multi-GPU se limita a split por capas, lo que puede limitar el escalado.
- Los expertos enrutados residen en RAM del host con LRU de VRAM, por lo que el rendimiento depende fuertemente del ancho de banda de memoria y del tamaño de la RAM del sistema.
- No se dispone de información sobre sesgos, tasas de alucinación ni cobertura idiomática del modelo base en la documentación proporcionada.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base StepFun antes de un uso comercial a gran escala.
- El repositorio pesa 431,5 GB y las descargas son parciales por pack; hay que prever espacio en disco y ancho de banda considerables.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fdehay/Step-3.7-Flash-Basalt
- Modelo base: https://huggingface.co/stepfun-ai/Step-3.7-Flash
- Fork del motor Basalt (rama step35): https://github.com/fdehay/basalt/tree/step35
- Rama de trabajo MTP: https://github.com/fdehay/basalt/tree/step35-mtp
