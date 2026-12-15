# MedMLX/merlin-report

## Resumen

Merlin report generation es una adaptación a MLX del modelo Merlin de Stanford para la generación automática de informes radiológicos de tomografía computarizada (TC) abdominal. El modelo combina un codificador de imágenes 3D que convierte el escaneo en tokens visuales con RadLLaMA-7b, un modelo de lenguaje especializado en radiología derivado de Llama 2, que redacta los hallazgos sección por sección (un apartado por sistema orgánico: hígado, páncreas, riñones, vasculatura, etc.).

El repositorio, publicado por MedMLX, contiene exclusivamente la conversión a MLX para Apple Silicon de los pesos originales de Stanford, con los pesos LoRA ya fusionados en el decodificador. El paquete ocupa 14,2 GB: 504 MB para el codificador de imágenes y adaptador en FP32, y 13,7 GB para el decodificador RadLLaMA-7b en FP16. Su relevancia radica en que permite ejecutar localmente en hardware Apple (con 16 GB de memoria pico) un sistema de generación de informes de TC abdominal, una tarea clínica de alto valor que normalmente requiere infraestructura GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de imágenes 3D (tipo ResNet) + adaptador + decodificador RadLLaMA-7b (transformer derivado de Llama 2) |
| Parametros totales | No disponible (repo de 14,2 GB; decodificador de 7B según nombre RadLLaMA-7b) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en FP32 para codificador y FP16 para decodificador) |
| Idiomas soportados | No disponible (informes en inglés según los ejemplos de la model card) |
| Licencia | Llama 2 Community License para decodificador y tokenizador; MIT para codificador de imágenes y adaptador |
| Formato de pesos | safetensors (MLX): `image.safetensors`, `decoder-1-of-4.safetensors` a `decoder-4-of-4.safetensors` |

## Arquitectura y entrenamiento

El sistema sigue un esquema imagen-a-texto en dos etapas. Un codificador de imágenes 3D procesa el volumen de TC en unidades Hounsfield y lo transforma en tokens de imagen mediante un adaptador; a continuación, RadLLaMA-7b genera el texto del informe condicionado por esos tokens. RadLLaMA-7b es un modelo de lenguaje especializado en radiología derivado de Llama 2, y en esta conversión se han fusionado los pesos LoRA entrenados por Stanford directamente en el decodificador. El checkpoint original de Stanford es `resnet_gpt2_best_stanford_report_generation_average_mtl.pt`, que contiene codificador, adaptador y LoRA.

La decodificación utiliza estrategia greedy con penalización de repetición de 1,2 y un límite de 128 tokens nuevos por sección, siguiendo la demo original de Stanford. El modelo genera los hallazgos organizados por sistemas orgánicos (tórax inferior, hígado y vía biliar, vesícula, bazo, páncreas, glándulas suprarrenales, riñones y uréteres, tracto gastrointestinal, cavidad peritoneal, pared abdominal, vejiga, próstata y vesículas seminales, vasculatura, ganglios linfáticos y sistema musculoesquelético). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de informes radiológicos a partir de volúmenes de TC abdominal en 3D (formato NIfTI, unidades Hounsfield).
- Generación seccionada por sistema orgánico, con la posibilidad de seleccionar qué secciones redactar mediante el parámetro `organ_systems`.
- Procesamiento de imágenes médicas 3D con codificador específico para TC.
- Generación de texto en inglés con terminología radiológica.
- Integración con el ecosistema MLX para Apple Silicon y con el paquete `medmlx` (incluye soporte MCP).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento en la información disponible.

## Casos de uso

- Borrador automático de informes de TC abdominal en investigación: el modelo genera los hallazgos por sección a partir del volumen de TC, sirviendo como punto de partida para revisión por radiólogos en estudios de validación.
- Evaluación de modelos de visión-lenguaje médicos: el repositorio permite reproducir experimentos de generación de informes sobre datasets públicos como AMOS22 en hardware Apple, facilitando comparaciones con el modelo original de Stanford.
- Prototipado clínico en entornos con Apple Silicon: con 16 GB de memoria pico en un M5 Max, se pueden ejecutar inferencias locales sin GPU dedicada, útil para demostraciones y pruebas de concepto.
- Investigación en procesamiento de lenguaje radiológico: RadLLaMA-7b puede emplearse para estudiar la generación de texto especializado en radiología y el efecto de los pesos LoRA fusionados.
- Integración en pipelines de investigación con MCP: el paquete `medmlx[mcp]` permite conectar el modelo a flujos de trabajo automatizados de análisis de imágenes médicas.
- Generación selectiva de secciones: mediante `organ_systems` se pueden redactar solo apartados concretos (por ejemplo, hígado o riñones), útil para estudios focalizados en órganos específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria pico MLX medida: 16,0 GB para las 13 secciones de una TC de 224×224×160 en un M5 Max.
- Hardware objetivo: Apple Silicon (MLX); el repositorio está etiquetado con `apple-silicon`.
- No se documentan requisitos para GPU NVIDIA ni compatibilidad con CUDA.
- Opciones de despliegue: paquete `merlin-mlx` (Python), CLI `medmlx run`, integración MCP mediante `medmlx[mcp]`.
- Latencia y throughput: no disponibles.
- Tamaño en disco: 14,2 GB (504 MB codificador + 13,7 GB decodificador).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedMLX/merlin-report | Decodificador 7B (RadLLaMA-7b) + codificador de imágenes | No disponible | Generación de informes de TC abdominal | Llama 2 Community License + MIT (codificador) | Hugging Face, MLX |
| Merlin original (Stanford MIMI) | Decodificador RadLLaMA-7b + codificador | No disponible | Generación de informes de TC abdominal | Llama 2 Community License | Checkpoint original en Hugging Face (stanfordmimi/Merlin) |
| StanfordAIMI/RadLLaMA-7b | 7B | No disponible | Modelo de lenguaje radiológico (sin codificador de imágenes) | Llama 2 Community License | Hugging Face |

La diferencia principal de `merlin-report` frente al checkpoint original de Stanford es el formato: pesos convertidos a MLX con los LoRA fusionados y diseño de tensores adaptado a Apple Silicon. Frente a RadLLaMA-7b aislado, añade el codificador de imágenes 3D y el adaptador necesarios para la tarea imagen-a-texto.

## Limitaciones y advertencias

- Modelo de investigación: la etiqueta `research` y el contexto de la model card indican que no está destinado a uso clínico directo; requiere validación y supervisión profesional.
- Riesgo de alucinación: como modelo generativo de texto médico, puede producir hallazgos inexistentes o referencias de imagen que no corresponden al escaneo (la propia model card advierte que referencias como "(3/401)" provienen de los informes de entrenamiento y no apuntan a la TC analizada).
- Entrada restringida: requiere TC en 3D en unidades Hounsfield y metadatos que confirmen modalidad, unidades e intensidad; no procesa otras modalidades de imagen.
- Idioma: los ejemplos de la model card están en inglés; no se documenta soporte multilingüe.
- Licencia: el decodificador y el tokenizador están sujetos a la Llama 2 Community License y su Acceptable Use Policy, con restricciones para uso comercial; el codificador y adaptador son MIT.
- Sesgos: no se documentan análisis de sesgos demográficos ni de subgrupos clínicos en la información disponible.
- Limitaciones de contexto: no se especifica la longitud de contexto del decodificador.
- Dependencia de plataforma: la conversión está orientada a MLX y Apple Silicon, lo que limita su despliegue en infraestructura GPU convencional.

## Enlaces

- Hugging Face: https://huggingface.co/MedMLX/merlin-report
- Archivos del repositorio: https://huggingface.co/MedMLX/merlin-report/tree/main
- Guía del modelo: https://medmlx.org/models/merlin-mlx/
- Repositorio GitHub: https://github.com/MedMLX/merlin-mlx#report-generation
- Notas técnicas: https://github.com/MedMLX/merlin-mlx/blob/main/docs/technical.md#report-generation
- Guía de instalación: https://github.com/MedMLX/merlin-mlx#install
- Paper MedMLX: https://www.medrxiv.org/content/10.64898/2026.10.28.26366762v1
- Paper Merlin (Nature, 2026): https://doi.org/10.1038/s41586-026-10181-8
- Checkpoint original de Stanford: https://huggingface.co/stanfordmimi/Merlin/tree/66dd07585de79e4d8d70d67806da88f3ccaa5a0c
- RadLLaMA-7b: https://huggingface.co/StanfordAIMI/RadLLaMA-7b/tree/bf6783d7d4a845159ebb6c2cccca0001cd1336cb
- Dataset AMOS22: https://doi.org/10.5281/zenodo.7262581
- Licencia MIT del codificador: https://huggingface.co/MedMLX/merlin-report/blob/main/LICENSE-MIT
- Licencia Llama 2: https://huggingface.co/MedMLX/merlin-report/blob/main/LICENSE
- Política de uso aceptable: https://huggingface.co/MedMLX/merlin-report/blob/main/USE_POLICY.md
