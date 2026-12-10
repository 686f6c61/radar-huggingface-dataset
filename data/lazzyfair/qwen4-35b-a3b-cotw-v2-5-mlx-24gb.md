# lazzyfair/Qwen4-35B-A3B-COTW-v2.5-MLX-24GB

## Resumen

Qwen4-35B-A3B-COTW-v2.5-MLX-24GB es una cuantizacion de 3 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, empaquetada en formato MLX por el autor independiente lazzyfair (bajo la marca "thecodeofthewest"). El objetivo es permitir que un modelo de arquitectura MoE con 35.037.607.040 parametros totales (la model card menciona 56,8B en el texto, dato que contradice el recuento real de safetensors) se ejecute en Macs Apple Silicon con 24 GB de memoria unificada, donde la version BF16 oficial requiere unos 113,7 GB. El repositorio ocupa 24,6 GB en disco y el autor reporta una carga en GPU de 13,8 GB.

La propuesta tecnica se apoya en tres decisiones: mantener los routers del MoE en BF16 (apenas 0,13 GB) para reducir la deriva en razonamiento de cadena larga, usar streaming desde SSD con `F_NOCACHE` para una tabla de lookup de 10,9 GB y emplear decodificacion especulativa con MTP (multi-token prediction) de K=3. Segun el autor, esto reduce la deriva (KL) un 35 % frente a una cuantizacion data-free del mismo tamano y mantiene el rendimiento en pruebas internas de trivia, matematicas y recuperacion en contexto largo.

Es relevante porque demuestra una via practica para ejecutar localmente un MoE multimodal de gran tamano con contexto de aproximadamente 61K tokens en hardware de consumo, a costa de un pipeline de ejecucion propio (`run.sh`) que sustituye a los cargadores estandar. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (familia Qwen4, tag `qwen4_moe`), con decodificacion especulativa MTP |
| Parametros totales | 35.037.607.040 (segun safetensors); la model card cita 56,8B de forma inconsistente |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmacion numerica) |
| Longitud de contexto | ~61K tokens (segun model card) |
| Tipos de cuantizacion | 3-bit (MLX), routers MoE en BF16; repo de 24,6 GB |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de la familia Qwen4, con capacidad multimodal de entrada imagen-texto. Esta publicacion no entrena el modelo: es una cuantizacion a 3 bits en formato MLX que preserva los pesos base sin modificarlos, segun el autor. La innovacion principal es el esquema de pesos que el autor denomina `B1_Hot64`: mantiene los controles de enrutamiento del MoE en BF16 a plena precision mientras el resto de pesos se cuantiza, y separa pesos "calientes" y "frios" para que los frios se transmitan desde SSD sin pasar por la cache de ficheros de macOS.

El runtime incluye decodificacion especulativa mediante MTP con K=3 (reporta 3,09 tokens por paso y 69,7 % de acierto del borrador), una cache de indice de atencion compacta (`CompactQSAIdxCache`) que reduce el pico de memoria en prompts largos y un ordenamiento en frio (`cold_sort`) que acelera el prefill. No se detalla la composicion del dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO; esos datos corresponden a la model card oficial de Qwen, no incluida aqui.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de aproximadamente 61K tokens.
- Razonamiento de cadena larga (la model card menciona `reasoning_effort` como parametro de la API, con niveles como "low").
- Entrada de imagenes (pipeline image-text-to-text) y salida de texto.
- Generacion de codigo, con streaming SSE y velocidades reportadas de hasta 57,7 tok/s.
- Recuperacion en contexto largo (prueba de needle con 4.749 tokens superada).
- Decodificacion especulativa integrada (MTP K=3) para acelerar la generacion.
- Compatibilidad con API OpenAI (`/v1/chat/completions`) a traves del servidor incluido.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Asistencia de codigo local en Mac: el modelo genera codigo en streaming a 40-57 tok/s sobre un servidor compatible con OpenAI, por lo que se puede conectar a Cline, Cursor u Open WebUI sin salir del equipo y sin depender de la nube.
- Analisis de documentos e imagenes en local: al aceptar entrada image-text-to-text y contexto de ~61K tokens, sirve para resumir capturas, diagramas o PDFs rasterizados junto con texto explicativo en un flujo privado.
- Razonamiento multi-turno con memoria larga: las pruebas de needle y recall multi-turno (4/4) indican que puede sostener conversaciones largas recordando detalles introducidos miles de tokens antes, util para tutoria o soporte tecnico interno.
- Prototipado de agentes con API OpenAI: el servidor expone `/v1`, de modo que frameworks que esperan la API de OpenAI pueden apuntar a `http://127.0.0.1:8080/v1` y usar el modelo como backend local para pruebas de pipelines de agentes.
- Evaluacion de cuantizaciones: util como referencia para comparar tecnicas de cuantizacion (routers en BF16, streaming desde SSD) frente a alternativas data-free, ya que el autor publica logs de evaluacion y metricas KL.
- Desarrollo en equipos con Macs de 24 GB: permite a un equipo con M4 Pro o similar ejecutar un MoE grande sin GPU dedicada, manteniendo 8-10 GB libres para el resto del sistema segun el autor.
- Investigacion sobre decodificacion especulativa: el MTP K=3 integrado y los datos de aceptacion del borrador permiten estudiar el equilibrio entre velocidad y fidelidad en hardware Apple.

## Benchmarks y rendimiento

Datos publicados por el autor (no verificados de forma independiente):

| Prueba | Cuant. data-free (C1) | BF16 original | Este build (B1_Hot64) |
|---|---:|---:|---:|
| Error primer token (KL, menor mejor) | 1,0232 | 0,0000 | 0,6766 |
| Deriva en razonamiento 500 tokens (KL) | 0,1149 | 0,0000 | 0,0747 |
| Trivia-24 (recall factual) | 23/24 | 23/24 | 24/24 |
| Matematicas paso a paso (n=8) | 7/8 | 7/8 | 7/8 |
| Needle 4.749 tokens / multi-turno | PASS · 4/4 | PASS · 4/4 | PASS · 4/4 |

Rendimiento en Apple M4 Pro de 24 GB (273 GB/s):

| Metrica | Antes | Este build |
|---|---:|---:|
| RAM GPU Metal activa | 14,7-14,8 GB | 13,8-14,5 GB |
| Pico de RAM Metal (prompt frio de 12,5K) | 16,66 GB | 15,78 GB |
| Prefill de 12.515 tokens | 43,17 s (289,9 tok/s) | 25,36 s (493,6 tok/s) |
| Codigo Python en streaming (SSE) | no disponible | 57,7 tok/s |

El autor indica explicitamente que no ha ejecutado suites completas como SWE-bench o AIME, y que no ha hecho comparativas de calidad frente a las cuantizaciones de Unsloth. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada: 13,8 GB en GPU segun el autor, con pico de 15,78 GB en prompts largos; requiere un Mac con al menos 24 GB de memoria unificada.
- Almacenamiento: 24,6 GB en disco; el streaming desde SSD necesita espacio libre y un SSD razonablemente rapido.
- GPU recomendadas: Apple Silicon M-series con 24 GB o mas (probado en M4 Pro); no es compatible con CUDA de forma nativa.
- GPU de consumo: si, en Macs de 24 GB; no aplica a RTX 4090 ni similares por el formato MLX.
- Despliegue: servidor propio incluido (`./run.sh`) compatible con la API OpenAI; el autor advierte de que los cargadores estandar (LM Studio, Ollama, `mlx_lm.server` sin modificar) no gestionan los pesos partidos ni el streaming `F_NOCACHE`.
- Latencia y throughput: prefill de 493,6 tok/s en prompt de 12,5K; generacion de 40-57 tok/s con MTP K=3; lectura de un prompt de 12.500 tokens en 25 s.

## Comparativa con modelos similares

| Version | Memoria / descarga | Ventaja | Limitacion |
|---|---|---|---|
| BF16 oficial | 113,7 GB RAM | Referencia sin perdida | No cabe en portatil |
| MLX 4-bit (p. ej. Unsloth) | repo de 35,5 GB | Mayor precision en Macs de 36 GB+ | Ajustado en 24 GB con contexto |
| GGUF 2-bit (p. ej. Unsloth UD-IQ2_XS) | 13,0 GB nucleo + 11,5 GB tabla + 2,9 GB sidecars | Multiplataforma con llama.cpp | No nativo MLX, sidecars mayores |
| Este build (COTW MLX) | 13,8 GB GPU, 24,6 GB disco | Nativo MLX, sin crecimiento de cache, vision y MTP compactos | Depende de runtime propio |

El autor aclara que no ha ejecutado comparativas de calidad frente a las cuantizaciones de Unsloth; solo compara tamanos y arquitectura publicados.

## Limitaciones y advertencias

- Solo ingles declarado: no hay soporte multilingue verificado, lo que limita su uso en castellano.
- Inconsistencia de datos: la model card cita 56,8B parametros mientras que los safetensors suman 35.037.607.040; conviene verificar antes de dimensionar despliegues.
- Benchmarks internos y no reproducidos de forma independiente; sin MMLU, HumanEval, GSM8K, SWE-bench ni AIME.
- Dependencia de un runtime propietario del autor (`run.sh`): no funciona con cargadores estandar y requiere compilar `runtime/ple_nocache.c` con clang de Apple.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion a 3 bits puede incrementarlo en dominios no cubiertos por las pruebas del autor.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el runtime ni sobre el rendimiento en produccion.
- El streaming desde SSD introduce dependencia del estado del disco y de la cache del sistema; el rendimiento puede degradarse con almacenamiento lento.
- Sin informacion sobre sesgos del modelo base ni sobre filtros de seguridad aplicados en esta publicacion.

## Enlaces

- Hugging Face: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-v2.5-MLX-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Vision general (Dispatch 01): https://research.cotw-comp.com/posts/qwen4-35b-a3b-mlx-24gb/
- Informe tecnico (Dispatch 02): https://research.cotw-comp.com/posts/qwen4-56b-on-24gb-macbook/
- Historia del proyecto (Dispatch 03): https://research.cotw-comp.com/posts/i-never-meant-to-build-a-local-model/
- Logs de evaluacion: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-v2.5-MLX-24GB/tree/main/evals
- Sitio del autor: https://thecodeofthewest.us
- Instagram del autor: https://www.instagram.com/thecodeofthewest
