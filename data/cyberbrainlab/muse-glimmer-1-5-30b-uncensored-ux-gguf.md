# CyberBrainLab/Muse-Glimmer-1.5-30B-Uncensored-UX-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-UX-GGUF es un repositorio de cuantizaciones GGUF publicadas por CyberBrainLab sobre el modelo base sin censura zaakirio/Muse-Glimmer-1.5-30B-Uncensored, a su vez derivado de meta-models/Muse-Glimmer-1.5-30B. El modelo original tiene 27.854.794.240 parametros (unos 27,9 B) y la cuantizacion esta orientada a despliegues de inferencia local en GPUs de 32 GB y 48 GB de VRAM, un tramo de memoria que el autor considera poco cubierto por otras opciones.

El paquete incluye dos variantes: UX-Q8_K_XL (32,3 GB sin imatrix, disenada para 48 GB) y UZ-Q4_K_XL (19,1 GB, cuantizada con imatrix, disenada para 32 GB). Segun el autor, el modelo esta orientado a programacion, con un rendimiento debil en japones pese a estar etiquetado como multilingue en ingles y japones. La relevancia actual radica en que ofrece una ruta concreta para ejecutar un modelo de ~28 B en una o dos RTX 3090/3090 Ti con contexto extendido (hasta 96K probados con cache KV en Q5) y decodificacion especulativa mediante un borrador DFlash.

La licencia declarada es Apache 2.0, aunque el license_link apunta a un fichero LICENSE del repositorio meta-models/Muse-Glimmer-1.5-30B. El modelo cuenta con 1.976 descargas y fue actualizado el 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles; 52 capas segun la tabla de tensores) |
| Parametros totales | 27.854.794.240 (~27,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | No especificada por el autor; 96K probados con una RTX 3090 Ti y cache KV en Q5 |
| Tipos de cuantizacion | UX-Q8_K_XL (BF16 en embeddings y attn_k/attn_v, Q8_0 en el resto, F32 en norms), UZ-Q4_K_XL (Q8_0/ Q6_K/ Q5_K/ Q4_K, F32 en norms), ambas GGUF |
| Idiomas soportados | Ingles y japones (el autor senala que el japones es debil) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo fuente no incluido en este repo) |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo es un transformer de 52 capas con atencion multi-cabeza estandar (tensores attn_k y attn_v preservados en BF16 o Q8_0 segun variante), embeddings y capa de salida en BF16 (UX-Q8) o Q8_0 (UZ-Q4), y normas en F32. No se han publicado detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni sobre procesos de RLHF o DPO.

La innovacion tecnica destacable es el proceso de uncensoring realizado por zaakirio mediante la herramienta Heretic, que reduce los guardarrailes de seguridad del modelo original. Sobre esa base, CyberBrainLab aplica cuantizacion con llama.cpp: UX-Q8_K_XL replica el layout de tipos de tensor de Unsloth (UD-Q8_K_XL para Muse Glimmer 30B 1.0) sin imatrix; UZ-Q4_K_XL es un layout propio cuantizado con imatrix. El ecosistema recomendado incluye dos componentes opcionales: un mmproj Q8_0 (2,06 GB, Unsloth) para entrada de imagen y un borrador DFlash INT4-Q4_K (1,88 GB, Meta) para decodificacion especulativa con `--spec-draft-n-max 7`.

## Capacidades

- Generacion de texto conversacional en ingles y japones.
- Programacion: el autor indica explicitamente que el modelo esta orientado a codigo.
- Entrada de imagen mediante el mmproj Q8_0 opcional (2,06 GB).
- Decodificacion especulativa mediante el borrador DFlash INT4-Q4_K, con hasta 139 tokens/s en codigo.
- Razonamiento de multiples pasos (etiquetas think presentes en el modelo original; no se detalla en la model card).
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp.
- Comportamiento menos restringido que la version original debido al uncensoring con Heretic.

## Casos de uso

- Programacion asistida local: el modelo alcanza 127-139 tokens/s generando codigo segun las mediciones del autor, lo que permite usarlo como asistente interactivo en IDE sobre una o dos GPUs de 24 GB.
- Despliegue en estacion de trabajo con 48 GB: UX-Q8_K_XL (32,3 GB) cabe en 2x24 GB con buena fidelidad respecto al BF16 (99,19 % de acuerdo Top-1, KLD medio 0,00078).
- Laboratorio de investigacion en seguridad de IA: el uncensoring con Heretic permite estudiar comportamientos sin filtros, aunque el propio autor advierte de la asuncion de responsabilidad.
- Procesamiento de documentos largos: con hasta 96K de contexto probados en una 3090 Ti con cache KV Q5, es viable para analisis de repositorios o documentos extensos.
- Analisis multimodal de imagenes: con el mmproj Q8_0 (2,06 GB) admite entrada visual, util para inspeccion de capturas o diagramas durante tareas de codigo.
- Evaluacion de calidad de cuantizaciones: las metricas KLD y Top-1 frente al BF16 permiten comparar esquemas de cuantizacion en pipelines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card si incluye metricas de fidelidad de cuantizacion frente al BF16 y velocidades de generacion:

| Metrica | UX-Q8_K_XL | UZ-Q4_K_XL | Q4_K_M con imatrix (referencia) |
|---|---|---|---|
| Acuerdo Top-1 | 99,19 % | 97,16 % | 96,17 % |
| KLD medio | 0,00078 | 0,00868 | 0,01490 |

Medido sobre un unico texto privado de validacion; el autor no reclama superior calidad frente a otras cuantizaciones.

Velocidad de generacion (tokens/s, borrador DFlash de longitud 7, contexto 32K):

| Configuracion | KV | Japones | Ingles | Codigo |
|---|---|---|---|---|
| UZ-Q4_K_XL, RTX 3090 Ti | F16 | 48 | 61 | 135 |
| UZ-Q4_K_XL, RTX 3090 Ti | Q8 | 51 | 62 | 127 |
| UZ-Q4_K_XL, RTX 3090 Ti | Q5 | 47 | 62 | 139 |
| UZ-Q4_K_XL, 3090 Ti + 3090 | F16 | 44 | 58 | 108-109 |
| UZ-Q4_K_XL, 3090 Ti + 3090 | Q8 | 48 | 55 | 129 |
| UZ-Q4_K_XL, 3090 Ti + 3090 | Q5 | 42 | 60 | 114 |
| UX-Q8_K_XL, 3090 Ti + 3090 | F16 | 29 | 43 | 84 |
| UX-Q8_K_XL, 3090 Ti + 3090 | Q8 | 30 | 45 | 91 |
| UX-Q8_K_XL, 3090 Ti + 3090 | Q5 | 31 | 56 | 80 |

## Requisitos de hardware

- VRAM: 32-48 GB para UX-Q8_K_XL (32,3 GB de pesos en disco); 19-32 GB para UZ-Q4_K_XL (19,1 GB) mas cache KV.
- GPU recomendadas: 2 x RTX 3090 Ti o RTX 3090 para Q8; segun el autor, la configuracion completa UZ-Q4 funciona en una RTX 3090 Ti con hasta 96K de contexto y cache KV Q5.
- Cabe en consumer GPU: si, en RTX 3090/3090 Ti en configuracion simple o doble. No se indica que quepa en GPUs de 16 GB sin cuantizaciones adicionales.
- Opciones de despliegue: llama.cpp; el ecosistema recomendado incluye mmproj de Unsloth y borrador DFlash de Meta para decodificacion especulativa.
- Latencia y throughput: 47-139 tokens/s segun variante, tipo de cache KV e idioma, segun las mediciones del autor (ver tabla).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CyberBrainLab/Muse-Glimmer-1.5-30B-Uncensored-UX-GGUF | ~27,9 B (GGUF) | 96K probados | Apache 2.0 | GGUF en HF |
| zaakirio/Muse-Glimmer-1.5-30B-Uncensored | ~27,9 B | no disponible | no disponible | HF (base de este repo) |
| meta-models/Muse-Glimmer-1.5-30B | no disponible | no disponible | Apache 2.0 (segun license_link) | HF |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | ~27,9 B | no disponible | no disponible | GGUF en HF (mmproj) |

No se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos especificos.
- Riesgo de alucinacion: no se ha evaluado ni documentado en la informacion disponible.
- El japones es debil segun el autor, aunque el modelo lo declare como idioma soportado.
- Licencia: Apache 2.0, pero el enlace a la licencia apunta al fichero LICENSE del repositorio meta-models/Muse-Glimmer-1.5-30B; conviene verificar antes de uso comercial.
- El uncensoring reduce los guardarrailes de seguridad; el autor declara que el usuario es responsable de su uso.
- Las cuantizaciones se midieron sobre un unico texto de validacion privado, sin afirmacion de superior calidad frente a otras.
- La variante UZ-Q4 no se probo en una tarjeta real de 32 GB.
- El autor no esta afiliado ni respaldado por Unsloth, Meta ni zaakirio.

## Enlaces

- Hugging Face: https://huggingface.co/CyberBrainLab/Muse-Glimmer-1.5-30B-Uncensored-UX-GGUF
- Modelo base original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo sin censura: https://huggingface.co/zaakirio/Muse-Glimmer-1.5-30B-Uncensored
- mmproj Q8_0 (Unsloth): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF/blob/main/mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf
- Borrador DFlash INT4-Q4_K (Meta): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF/blob/main/dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf
- Referencia de layout: https://huggingface.co/unsloth/Muse-Glimmer-30B-GGUF
- Licencia enlazada: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
