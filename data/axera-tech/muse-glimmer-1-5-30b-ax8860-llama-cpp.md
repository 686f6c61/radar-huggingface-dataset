# AXERA-TECH/Muse-Glimmer-1.5-30B-AX8860-llama.cpp

## Resumen

Muse-Glimmer-1.5-30B es un modelo multimodal de tipo image-text-to-text desarrollado sobre el modelo base meta-models/Muse-Glimmer-1.5-30B-GGUF y empaquetado por AXERA-TECH para ejecutarse en sus aceleradores NPU AX8860 y AX8860P mediante llama.cpp con el backend ggml-axera. Combina un tronco de lenguaje denso de 27,85 mil millones de parametros con un codificador visual ViT-G/14 de 50 capas y 1,8 mil millones de parametros, con una ventana de contexto de hasta 256K tokens.

La relevancia de esta publicacion radica en que demuestra inferencia multimodal de un modelo de casi 28B en un SoC de borde (48 GiB de CMM) con cuantizacion INT4-Q4_K estandar, alcanzando 1.600 t/s en prefill de 2K tokens y 10,88 t/s en decodificacion de texto, todo ejecutado en NPU sin retorno a CPU. Se distribuye como GGUF compatible con llama.cpp junto con pesos de proyeccion multimodal, un modelo borrador opcional para decodificacion especulativa DFlash2 y binarios ARM64 precompilados para la placa.

El modelo esta orientado a despliegues en el borde con requisitos de privacidad y latencia controlada: comprension de imagen y texto, OCR en escenas reales y generacion de codigo o SVG, con servicio compatible con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (tronco de lenguaje) + codificador visual ViT-G/14 de 50 capas con proyeccion multimodal |
| Parametros totales | 27.854.794.240 (27,85B) en el tronco de lenguaje; ~1,8B adicionales en el codificador visual |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 256K tokens (262.144); 32K por defecto en el modo servicio con vision |
| Tipos de cuantizacion | INT4-Q4_K (pesos principales), INT4 (proyeccion visual mmproj) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0, con LICENSE y USAGE_POLICY.md heredados del modelo base |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de transformer denso para el tronco de lenguaje, con 27,85B de parametros, acoplada a un codificador visual ViT-G/14 de 50 capas y aproximadamente 1,8B de parametros que se conecta mediante una proyeccion multimodal (`mmproj-...gguf`). El contexto maximo declarado es de 256K tokens, y el empaquetado permite desactivar la vision para dedicar toda la capacidad de memoria al contexto largo.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion como RLHF o DPO en el modelo base. En el plano de la inferencia, el despliegue incorpora dos innovaciones relevantes: ejecucion completa en la NPU mediante el backend ggml-axera (prefill y decodificacion sin retorno a CPU) y un esquema opcional de decodificacion especulativa DFlash2 con un modelo borrador de 1,80 GiB, que en prompts cortos eleva la generacion de codigo de 10,88 t/s a 34,54 t/s (3,26x, con longitud media de aceptacion de 5,12 tokens).

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Comprension de imagen y texto (image-text-to-text) con codificador ViT-G/14 de 50 capas.
- OCR en escenas reales: la model card reporta identificacion correcta de rotulos como "M1 SOL / SEVILLA" y "EMT MADRID" en una imagen de calle.
- Generacion de codigo y de artefactos estructurados como SVG (ejemplo de pelican.svg generado en placa).
- Contexto largo de hasta 256K tokens en modo texto.
- Servicio compatible con la API de OpenAI (`/v1/chat/completions`), apto para integracion directa en aplicaciones existentes.
- Herramientas de linea de comandos incluidas: llama-cli, llama-server, llama-completion, llama-bench, llama-mtmd-cli y llama-perplexity.
- Soporte de plantillas de chat mediante `--jinja` integrado en los scripts de arranque.
- Decodificacion especulativa opcional DFlash2 con modelo borrador dedicado.
- No se documenta soporte de tool calling, function calling ni de modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en el borde: el modelo gestiona conversaciones multi-turno con hasta 256K tokens de contexto en modo texto, lo que permite mantener historiales largos de cliente sin recuperacion externa y con la API compatible de OpenAI ya integrada.
- OCR y extraccion de datos en entornos sin nube: el codificador ViT-G/14 identifica texto en escenas reales (rotulos, matricula de vehiculos, carteles) con 1,71 s de codificacion visual, adecuado para inspeccion de documentos o control de flotas en placa local.
- Asistente de accesibilidad para personas con discapacidad visual: descripcion de imagenes en dos frases con un TTFT de 3,78 s y decodificacion a 10,54 t/s, ejecutado completamente en dispositivo sin enviar imagenes a servidores externos.
- Generacion de codigo asistida en puesto de trabajo local: con DFlash2 activado en prompts cortos alcanza 34,54 t/s, suficiente para autocompletado interactivo de funciones o generacion de componentes SVG y vistas graficas.
- Analisis de imagenes industriales o de vigilancia: el modelo cabe en 48 GiB de CMM (34,03 GiB usados en modo multimodal), por lo que puede desplegarse en un equipo industrial o vehiculo para clasificar y describir escenas en tiempo real.
- Procesamiento de documentos largos en chino e ingles: el modo texto a 256K tokens permite resumir y consultar informes extensos o contratos bilingues sin fragmentacion, reduciendo el riesgo de perdida de contexto.
- Integracion como microservicio interno: el servidor llama-server expone endpoints OpenAI sobre el puerto 8080, de modo que aplicaciones web o pipelines internos pueden consumirlo con el SDK estandar de OpenAI sin adaptaciones.

## Benchmarks y rendimiento

Mediciones en placa AX8860P (4 nucleos NPU, 48 GiB CMM, build 72c2dc2c7), en estado caliente:

| Prueba | Resultado |
|---|---|
| Prefill pp512 | 1.337,5 t/s |
| Prefill pp2048 | 1.600,3 t/s |
| Prefill pp4096 | 1.506,1 t/s |
| Decode tg128 | 10,88 t/s |
| Codificacion visual (50L ViT-G/14, imagen de 1.140 tokens) | ~1,71 s |
| TTFT imagen-texto | 3.782 ms |
| Decode multimodal | 10,54 t/s |
| Decode con DFlash2 (n_max=7, codigo, prompt corto) | 34,54 t/s (3,26x, 5,12 tokens aceptados de media) |
| Pico de memoria con DFlash2 | 39,13 GiB CMM |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Dispositivo objetivo: placas AXERA AX8860 y AX8860P con 48 GiB, 64 GiB o 112 GiB de CMM y SDK V0.9.0 o superior. La medicion de la model card usa 48 GiB, con 34,03 GiB de CMM en modo multimodal y 2,14 GiB de VmRSS del sistema operativo.
- Pesos: 14,60 GiB (modelo principal Q4_K), 1,59 GiB (proyeccion visual INT4) y 1,80 GiB adicionales si se activa el borrador DFlash2, que eleva el pico a 39,13 GiB de CMM.
- No se documenta soporte en GPU consumer del tipo RTX 4090 ni en NVIDIA A100/H100; el repositorio incluye unicamente binarios ARM64 compilados con el backend ggml-axera.
- Opciones de despliegue: llama-server (servicio compatible con OpenAI, puerto 8080), llama-cli, llama-completion, llama-mtmd-cli y llama-bench, lanzables mediante `run.sh` y `bench.sh`.
- Latencia y throughput esperados: TTFT de 3,78 s en multimodal con imagen de 1.140 tokens, decode de ~10,5-10,9 t/s y hasta 34,54 t/s con DFlash2 en prompts cortos. La primera ejecucion compila y cachea en AXERA_CACHE_DIR, lo que incrementa la latencia inicial.
- Recomendacion de parada: enviar SIGINT (Ctrl+C) para liberar correctamente los recursos de NPU y la memoria CMM.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (ni rendimiento del modelo base sin cuantizar ni mediciones de otras alternativas de la misma categoria en AX8860). Se indica "no disponible".

## Limitaciones y advertencias

- El modelo solo cubre ingles y chino de forma declarada; es previsible un rendimiento inferior en castellano u otros idiomas.
- La cuantizacion INT4-Q4_K introduce perdida de precision frente al modelo base; el modelo base en precision completa no se ha evaluado en esta ficha.
- El modo multimodal arranca con 32K tokens de contexto por defecto; para los 256K hay que desactivar la vision (VISION=0), lo que excluye la entrada de imagenes en ese modo.
- DFlash2 esta desactivado por defecto y "en optimizacion" para prompts largos; su uso eleva el pico de memoria de 34,03 GiB a 39,13 GiB, lo que reduce el margen en placas de 48 GiB.
- La primera ejecucion compila y cachea el modelo, de modo que la latencia inicial no representa el estado estable.
- Riesgo de alucinacion no cuantificado: no se han publicado tasas de error ni evaluaciones de fidelidad en la informacion disponible.
- Licencia Apache-2.0 para los pesos, pero el uso queda sujeto adicionalmente al USAGE_POLICY.md heredado del modelo base, que debe revisarse antes de un uso comercial productivo.
- Despliegue restringido de facto a placas AXERA AX8860/AX8860P con ARM64 y backend ggml-axera; los binarios no son portables a otras plataformas sin recompilacion.
- El modelo no documenta soporte de tool calling ni agentes multi-paso, por lo que no es adecuado para automatizaciones que dependan de esas capacidades sin capa adicional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AXERA-TECH/Muse-Glimmer-1.5-30B-AX8860-llama.cpp
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Licencia y politica de uso: LICENSE y USAGE_POLICY.md en el repositorio (secciones enlazadas desde la model card)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
