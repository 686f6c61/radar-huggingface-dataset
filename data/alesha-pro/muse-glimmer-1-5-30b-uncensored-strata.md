# alesha-pro/Muse-Glimmer-1.5-30B-Uncensored-Strata

## Resumen
Muse-Glimmer-1.5-30B-Uncensored-Strata es un paquete todo-en-uno publicado por alesha-pro que reúne, sin modificar los pesos, cuatro variantes del modelo multimodal Muse Glimmer 1.5 30B de Meta Superintelligence Labs: los pesos INT4 cuantizados durante el entrenamiento (QAT), el drafter DFlash-2 para decodificación especulativa y los GGUF de precisión mixta GSQ-RCO producidos por ISTA-DASLab. La capa "Uncensored" no modifica los pesos: se implementa mediante un vector de direcciones de rechazo de 1,36 MB (`direction.1` .. `direction.51`) que se aplica en tiempo de ejecución con proyección optativa (`--cvec`), de modo que el comportamiento sin censura se puede activar y desactivar sin recargar otro modelo.

El valor diferencial del repositorio es el motor asociado, Strata en su rama `muse-glimmer15-sm86`: un motor CUDA para Ampere (`sm_86`) que ejecuta tanto los safetensors INT4 empaquetados como los GGUF GSQ-RCO nativos sobre tensor cores INT8, con atención KV global INT8, un CUDA Graph por ronda especulativa DFlash-2 y paralelismo tensorial por PCIe P2P entre 2 o 4 GPU sin NVLink.

El resultado es una ventana de contexto de 256K ejecutable en 11,8 GB de VRAM (tarjeta de 12 GB) con el cuantizado IQ2_XS, o en 11,76 GB con IQ3_XXS, lo que sitúa un modelo de 30B con visión y contexto largo al alcance de GPU de consumo. Con 43.743 descargas en apenas tres días desde su publicación, se ha convertido en una de las referencias prácticas para servir este modelo en hardware asequible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles concretos no disponibles |
| Parametros totales | 30B (la model card indica un recuento de parametros sin verificar; el tamano nominal es 30B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K |
| Tipos de cuantizacion | INT4 empaquetado (QAT, pesos oficiales de Meta); GGUF GSQ-RCO en IQ2_XS, IQ2_S, IQ3_XXS e IQ3_S; drafter DFlash-2 en Q4_K |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (packed INT4) y GGUF (GSQ-RCO + mmproj) |
| Tarea (pipeline) | image-text-to-text |
| Repo | 74,2 GB |
| Ultima actualizacion | 22 de diciembre de 2026 |

## Arquitectura y entrenamiento
El modelo base es Muse-Glimmer-1.5-30B, un modelo multimodal de Meta Superintelligence Labs entrenado con cuantización consciente del entrenamiento (QAT) para producir pesos INT4 empaquetados que se distribuyen en safetensors y ejecutan en tensor cores. El repositorio no documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

Sobre esa base, ISTA-DASLab publica los GGUF de precisión mixta GSQ-RCO (`IQ2_XS`, `IQ2_S`, `IQ3_XXS`, `IQ3_S`), que asignan bits por capa en lugar de aplicar una cuantización uniforme, más proyector multimodales `mmproj` y mapas de asignación de tensores. Para acelerar la decodificación se incluye DFlash-2, un drafter de decodificación especulativa en INT4 empaquetado (y en Q4_K para GGUF); en el motor Strata cada ronda especulativa se ejecuta con un CUDA Graph capturado. La eliminación de censura no es un fine-tuning ni una abliteración destructiva: el fichero de 1,36 MB contiene 51 direcciones de rechazo extraídas del modelo que el motor proyecta fuera de las activaciones si se lanza con `--cvec`, con un coste de memoria despreciable.

## Capacidades
- Generación de texto multimodal con entrada de imagen y texto (pipeline `image-text-to-text`, soporte de proyector `mmproj`).
- Ventana de contexto de 256K tokens, suficiente para documentos extensos, repositorios o conversaciones multi-turno largas.
- Operación sin censura configurable en tiempo de ejecución: la model card reporta 0/64 rechazos en Harmful-Val con el vector activado.
- Decodificación especulativa DFlash-2 soportada por el motor, con 1 drafter en INT4 empaquetado y en Q4_K.
- Ejecución en cuantizaciones muy agresivas (hasta IQ2_XS) manteniendo el contexto completo según el autor.
- Paralelismo tensorial TP2/TP4 over PCIe P2P sin NVLink.
- Soporte de tool calling, agentes y modo de razonamiento extendido: no disponible en la información proporcionada.
- Idiomas: no disponible.

## Casos de uso
- Inferencia local con 256K de contexto en una sola RTX 3090 o 4090: usando `IQ3_XXS` (11,76 GB) o `IQ2_XS` (10,56 GB) y `--vram-budget 12G`, el modelo carga la ventana completa para analizar documentos o repositorios sin trocear.
- Procesamiento documental con imágenes: al ser multimodal, se puede pasar capturas de PDF, tablas o diagramas junto al texto para extraer información estructurada en un único prompt largo.
- Despliegue en estaciones de trabajo con 2 o 4 RTX 3090 usadas: el paralelismo TP2/TP4 por PCIe del motor Strata permite repartir pesos y KV cache sin NVLink, alcanzando throughput de 470 tok/s sostenidos y 861 tok/s de pico según el autor.
- Investigación sobre seguridad y abliteración: el vector de rechazo conmutable en runtime permite comparar el mismo modelo con y sin la proyección en un entorno controlado, sin tener que mantener dos pesos distintos.
- Evaluación de cuantizaciones extremas: el repo ofrece cuatro niveles GSQ-RCO con tamaños de 10,99 a 12,63 GB para estudiar la degradación de calidad del modelo, con la nota de que IQ3_XXS conserva el 99,7 % de calidad.
- Decodificación especulativa en producción: con el drafter DFlash-2 y los cuantizados empaquetados, el repo permite medir latencia y throughput reales con INT4 en 4x RTX 3090 (541,3 tok/s reportados).
- Despliegue de servicios conversacionales sin filtros en entornos de investigación cerrados, aprovechando los 256K de contexto para mantener historiales largos sin resumen.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo aporta métricas de rendimiento del motor y la evaluación de rechazos:

| Metrica | Valor |
|---|---|
| GSQ-RCO 1x 3090 | 324,3 tok/s |
| GSQ-RCO 4x 3090 | 470 tok/s sostenidos / 861 tok/s de pico |
| Packed INT4 4x 3090 | 541,3 tok/s |
| Harmful-Val con vector activado | 0/64 refusals |
| Calidad IQ3_XXS (relativa) | 99,7 % |

## Requisitos de hardware
- VRAM para inferencia con 256K de contexto: 10,56 GB con IQ2_XS (128K + DFlash en 11,68 GB), 11,76 GB con IQ3_XXS (256K + DFlash en 14,10 GB); el motor permite fijar `--vram-budget 12G|16G`.
- GPU recomendadas: RTX 3090 (Ampere sm_86), RTX 4090, y configuraciones multi-GPU con 2 o 4 RTX 3090; no se indica compatibilidad con Ampere de gama inferior ni con arquitecturas distintas a sm_86 en la rama del motor.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB (IQ2_XS o IQ3_XXS con la ventana completa) y de 16 GB (IQ3_XXS con DFlash activado).
- Opciones de despliegue: el motor recomendado es Strata (`alesha-pro/Strata`, rama `muse-glimmer15-sm86`), que ejecuta INT4 empaquetado y GGUF GSQ-RCO nativos en tensor cores INT8. El repo incluye los GGUF estándar y el `mmproj` para backends GGUF, aunque no se documentan otros motores en la información disponible.
- Latencia y throughput: 324,3 tok/s con 1x 3090 en GSQ-RCO; 470 tok/s sostenidos y 861 tok/s de pico con 4x 3090; 541,3 tok/s en INT4 empaquetado con 4x 3090.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de alternativas de la misma categoría en la información proporcionada. Como pieza de comparación se puede usar el propio linaje del modelo:

| Version | Formato | Peso en disco | VRAM GPU | Driver |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4 (Meta) | safetensors INT4 | no disponible en la información | no disponible | Strata o stack de Meta |
| GSQ-RCO IQ2_XS (ISTA-DASLab) | GGUF | 10,99 GB | 8,30 GB | Strata, llama.cpp y similares |
| GSQ-RCO IQ2_S | GGUF | 11,81 GB | 9,12 GB | Strata |
| GSQ-RCO IQ3_XXS | GGUF | 12,63 GB | 9,94 GB | Strata |
| Strata pack (este repo) | safetensors + GGUF + drafter + vector | 74,2 GB | desde 10,56 GB | Strata |

## Limitaciones y advertencias
- La cuantización extrema (IQ2_XS, IQ2_S) sacrifica calidad frente a INT4 empaquetado; IQ2_XS es el nivel más agresivo y solo está recomendado como opción de arranque, mientras que IQ3_XXS se presenta como el punto de equilibrio (99,7 % de calidad).
- El motor recomendado depende de Ampere `sm_86` y de un repositorio de terceros (`alesha-pro/Strata`); no se documenta soporte para otras arquitecturas en la información disponible.
- La etiqueta "Uncensored" implica que el modelo puede producir contenido que la versión base rechazaría; su uso es responsabilidad del operador y puede chocar con políticas de uso de plataformas o requisitos legales.
- No se enumeran los idiomas soportados ni se han publicado benchmarks de calidad estándar; conviene evaluar el modelo en la tarea concreta antes de producción.
- La licencia Apache 2.0 se aplica al paquete, pero algunos componentes son copias de terceros (Meta, ISTA-DASLab) y conviene revisar sus términos individuales.
- El recuento de parámetros es "sin verificar" según el propio aviso de Hugging Face; el tamaño real de pesos debe tomarse de los ficheros, no del nombre.
- La información sobre tool calling, agentes y coherencia en contextos de 256K no está disponible; no se debe asumir que el modelo mantenga el rendimiento en ventanas extremas.

## Enlaces
- Repositorio principal: https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-Uncensored-Strata
- Modelo base INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Drafter INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- GGUF GSQ-RCO: https://huggingface.co/ISTA-DASLab/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Vector de rechazo: https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction
- Motor Strata (rama sm86): https://github.com/alesha-pro/Strata/tree/muse-glimmer15-sm86
- Motor Strata (upstream): https://github.com/d0rc/Strata
- Perfil del autor del motor: https://x.com/mhelcig
