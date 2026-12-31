# HydraLabs/MAGI-2-Abliterated

## Resumen
MAGI-2 Abliterated es una modificación de investigación independiente y no comercial del modelo MAGI-2, publicada por HydraLabs bajo la denominación HYD2. El proyecto no es un modelo nuevo desde cero: redefine cómo el codificador de texto Qwen3.5-27B procesa las indicaciones (prompts) mediante una edición direccional de pesos, manteniendo intactos los pesos originales de vídeo, imagen y audio de MAGI-2 en sus dos perfiles disponibles.

La edición afecta a 92 matrices de proyección en las capas de lenguaje 16 a 61 del codificador, aplicando una actualización de rango uno en FP64 antes de redondear a BF16. El resultado es un codificador modificado que alimenta dos perfiles de vídeo: INT4 (expertos cuantizados, decodificador Wan) y BF16 (pesos originales, decodificador Turbo). El repositorio ocupa 21,4 GB en Hugging Face, aunque la instalación completa de cada perfil asciende a cientos de gigabytes.

Es relevante ahora porque explora una técnica de edición direccional ("abliteration") sobre un codificador de texto acoplado a un generador de vídeo de gran escala, con un kit de instalación reproducible que incluye sumas de verificación y manifiestos de cambios de pesos. La model card aclara de forma explícita que el experimento no demuestra cambios en el comportamiento de rechazo, y que la calidad de salida no se ha medido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vídeo generativo con codificador de texto Qwen3.5-27B modificado; perfil INT4 con decodificador Wan y perfil BF16 con decodificador Turbo |
| Parámetros totales | no disponible (el modelo base es Qwen3.5-27B; el tamaño de los decodificadores de vídeo no se detalla) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT4 (perfil cuantizado) y BF16 (perfil original) |
| Idiomas soportados | no disponible |
| Licencia | magi-model-community-license-v1 (con restricciones comerciales en la sección III, restricciones de entrenamiento en la V.2 y reglas de uso aceptable en el anexo 1) |
| Formato de pesos | safetensors |
| Tamaño del repo | 21,4 GB (el kit; instalación completa de INT4: 350,47 GB; BF16: 1.024,51 GB) |
| Edición del codificador | 92 matrices (una proyección de salida de atención y una proyección descendente de MLP por capa) en capas 16–61 |
| Modelos base | Qwen/Qwen3.5-27B, RadixArk/MAGI-2-INT4, sand-ai/MAGI-2 |

## Arquitectura y entrenamiento
El núcleo del proyecto es un codificador de texto basado en Qwen3.5-27B al que se aplica una edición direccional sobre 92 matrices: por cada capa entre la 16 y la 61 se modifican la proyección de salida de la atención y la proyección descendente del MLP. El conversor sustrae una actualización de rango uno calculada en FP64 y redondea directamente a BF16; nueve de los once shards de pesos cambian, mientras que los otros dos coinciden byte a byte con los archivos originales de Qwen3.5-27B.

El mismo codificador BF16 alimenta dos perfiles de vídeo. El perfil INT4 emplea expertos cuantizados y el decodificador Wan; el perfil BF16 emplea los pesos originales de MAGI-2 y el decodificador Turbo. Ambos conservan los pesos de vídeo, imagen y audio de sus releases respectivas. No se documenta el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO, ya que el proyecto consiste en una edición de pesos post-hoc y no en un reentrenamiento. La model card indica que el experimento con codificador original y editado generó las cuatro escenas, pero no establece ningún cambio en el comportamiento de rechazo.

## Capacidades
- Generación de vídeo a partir de texto (pipeline text-to-video).
- Generación de imagen y audio asociada a los pesos retenidos de MAGI-2 en cada perfil.
- Procesamiento de indicaciones mediante el codificador Qwen3.5-27B, con la modificación direccional en las capas 16–61.
- Dos configuraciones de inferencia alternativas según el equilibrio entre requisitos de VRAM y fidelidad de pesos.
- Kit de instalación reproducible con verificación criptográfica (SHA256SUMS, manifiestos de encoder y shards).
- Soporte de instalación en Linux con Python 3.12 mediante el script `hyd2.py`.
- No disponible: tool calling, modo de razonamiento explícito, capacidades de agente o multiturno conversacional documentadas.

## Casos de uso
- Investigación sobre edición direccional de codificadores: el modelo permite comparar el codificador original de Qwen3.5-27B con el editado en las mismas indicaciones, con diferencias de características de prompt medidas entre el 1,99 % y el 6,11 % en L2 relativo sobre cuatro prompts.
- Generación de vídeo en entornos de investigación con un solo acelerador: el perfil INT4 está pensado para una RTX PRO 6000 Blackwell de 96 GB con offload al host, lo que facilita experimentos que en BF16 requerirían ocho GPUs.
- Validación de pipelines de audio, imagen y vídeo: los pesos de códec (Wan, Turbo, EAR y estadísticas de audio) pueden verificarse en CPU antes de ejecutar la generación, lo que permite auditar la instalación.
- Reproducibilidad de artefactos de investigación: el kit incluye hashes por archivo de entrada y salida para los nueve shards reconstruidos en CPU, lo que sirve para replicar experimentos y comparar revisiones.
- Estudio de cuantización en modelos de vídeo de gran escala: la coexistencia de perfiles INT4 y BF16 facilita comparar el impacto de la cuantización en la generación final.
- Formación y auditoría de licencias: el proyecto documenta restricciones de uso comercial y reglas de uso aceptable, útil para equipos que evalúan la viabilidad legal de un despliegue de investigación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta verificaciones de integridad y métricas de cambio de representación (diferencias L2 relativas de 1,99 % a 6,11 % en cuatro prompts), que cuantifican la alteración del codificador y no la calidad de la generación. También se indica que la ruta de vídeo BF16 no se ha renderizado en el estudio.

## Requisitos de hardware
- Perfil INT4: instalación de 350,47 GB y referencia de 1 × RTX PRO 6000 Blackwell con 96 GB de VRAM y offload al host; se recomienda NVMe rápido, unos 400 GB libres y preferiblemente 256 GiB o más de memoria del sistema.
- Perfil BF16: instalación de 1.024,51 GB y referencia de 8 GPUs de aproximadamente 240 GB cada una.
- Archivos comunes a ambos perfiles: aproximadamente 59,42 GB; ambos perfiles juntos ocupan 1.315,56 GB en unidades decimales.
- No cabe en GPU de consumo: los requisitos mínimos documentados superan ampliamente la VRAM de tarjetas como la RTX 4090.
- Despliegue: instalación en Linux con Python 3.12 mediante el kit `hyd2.py` y los entornos de inferencia del Cookbook; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Perfil / decodificador | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAGI-2 Abliterated (HydraLabs) | Base Qwen3.5-27B; decodificadores no detallados | no disponible | INT4 + Wan / BF16 + Turbo | magi-model-community-license-v1 | Hugging Face, 21,4 GB de kit |
| MAGI-2 (sand-ai) | no disponible | no disponible | Pesos originales BF16 + Turbo | MAGI Model Community License | Hugging Face |
| MAGI-2-INT4 (RadixArk) | no disponible | no disponible | Expertos cuantizados INT4 + Wan | MAGI Model Community License | Hugging Face |
| Qwen3.5-27B (Qwen) | 27B (codificador de texto) | no disponible | Codificador de texto | no disponible | Hugging Face |

## Limitaciones y advertencias
- Se trata de una modificación de investigación no comercial; la licencia MAGI Model Community License v1 impone restricciones comerciales (sección III) y de entrenamiento (sección V.2), además de reglas de uso aceptable (anexo 1).
- La generación y distribución de contenido pornográfico está prohibida de forma explícita.
- Los servicios de inferencia de terceros requieren permiso escrito independiente, incluso si son gratuitos.
- La model card advierte de que el experimento no demuestra ningún cambio en el comportamiento de rechazo; la etiqueta "abliterated" designa la edición direccional, no una garantía de comportamiento.
- La ruta de vídeo BF16 no se ha renderizado en el estudio, por lo que no hay evidencia de calidad de salida en ese perfil.
- Las métricas de cambio de representación (1,99 %–6,11 %) no equivalen a calidad de salida; no se ha evaluado la fidelidad de la generación.
- El estado del proyecto indica que el instalador está disponible pero la transferencia de checkpoints está en curso, por lo que debe usarse la instalación desde fuentes fijadas hasta que los archivos estén verificados.
- El proyecto es independiente de los publicadores originales de MAGI-2 (Sand AI); los derechos de autor pertenecen a SANDAI PTE. LIMITED.
- No se documentan sesgos conocidos, idiomas soportados ni riesgos de alucinación específicos.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/HydraLabs/MAGI-2-Abliterated
- Modelo base Qwen3.5-27B: https://huggingface.co/Qwen/Qwen3.5-27B
- Modelo base MAGI-2-INT4: https://huggingface.co/RadixArk/MAGI-2-INT4
- Modelo base MAGI-2: https://huggingface.co/sand-ai/MAGI-2
- Cookbook del proyecto: COOKBOOK.md (en el repositorio)
- Guía de uso en turco: KULLANIM-TR.md (en el repositorio)
- Licencia: LICENSE (en el repositorio)
- Avisos de componentes: NOTICE (en el repositorio)
- Términos de dirección: licenses/Direction-terms.txt (en el repositorio)
- Verificaciones y manifiestos: checks/weights.json, checks/conditioning.json, checks/adapter.json, checks/vae.json, checks/configs.json, encoder-manifest.json, component.json, runtime-lock.json, SHA256SUMS (en el repositorio)
