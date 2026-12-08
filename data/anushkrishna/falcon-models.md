# anushkrishna/falcon-models

## Resumen

`anushkrishna/falcon-models` no es un modelo único, sino un repositorio de distribución multi-pack que agrupa artefactos de traducción automática y un modelo instructivo en árabe, preparados para la aplicación de escritorio Falcon. El repositorio contiene cinco packs: ALLaM-7B-Instruct-preview en formato GGUF Q4_K_M para llama.cpp, y cuatro pares de traducción basados en Marian y convertidos a CTranslate2 int8 (inglés→árabe, árabe→inglés, inglés→urdu y urdu→inglés).

Los modelos de traducción árabe, denominados Saqr v1.4 (en→ar) y Saqr v1.3 (ar→en), parten de los modelos OPUS-MT de Helsinki-NLP (`opus-mt-tc-big-en-ar` y `opus-mt-tc-big-ar-en`) y han sido afinados por el autor. Los pares de urdu reutilizan los modelos precompilados del proyecto quickmt sin modificaciones, salvo el renombrado de los ficheros del tokenizador. El pack ALLaM se marca como legacy y está deshabilitado en las compilaciones actuales de Falcon.

El interés de este repositorio es práctico: ofrece artefactos listos para producción (CTranslate2 int8 y GGUF cuantizado) con hashes SHA-256 verificables, revisión upstream fijada y licencias documentadas por pack. No es un modelo para cargar con Transformers, sino un catálogo de descarga que la aplicación Falcon consume durante la instalación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multi-pack: ALLaM (transformer decoder-only, 7B) en GGUF; Marian (transformer encoder-decoder) en CTranslate2 int8 para los pares de traducción |
| Parametros totales | 7.000.559.616 (dato de safetensors, corresponde al pack ALLaM); tamaño de los modelos Marian no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF, ALLaM); int8 (CTranslate2, packs Marian) |
| Idiomas soportados | Inglés, árabe, urdu |
| Licencia | Apache-2.0 (ALLaM) y CC-BY-4.0 (upstream OPUS-MT y quickmt); los packs Saqr se rigen por términos propios del proyecto Saqr. Licencia agregada del repo: apache-2.0-and-cc-by-4.0-per-pack |
| Formato de pesos | GGUF (ALLaM), CTranslate2 `model.bin` (Marian), safetensors (referencia de parámetros) |

## Arquitectura y entrenamiento

El repositorio agrupa dos familias arquitectónicas distintas. Por un lado, ALLaM-7B-Instruct-preview es un transformer decoder-only de 7B parámetros desarrollado originalmente por NCAI/SDAIA y mantenido en el repositorio HUMAIN. Falcon lo ha convertido a GGUF y cuantizado a Q4_K_M; el GGUF incluye tokenizador y plantilla de chat. Por otro, los cuatro packs de traducción usan la arquitectura Marian (transformer encoder-decoder), base de la familia OPUS-MT de la Universidad de Helsinki.

Los packs árabes Saqr han sido afinados por el autor a partir de `opus-mt-tc-big-en-ar` (Saqr v1.4) y `opus-mt-tc-big-ar-en` (Saqr v1.3), y convertidos a CTranslate2 int8. Los packs de urdu son los modelos precompilados de quickmt, byte a byte, con solo el renombrado de `src.spm.model`/`tgt.spm.model` a `source.spm`/`target.spm`. No se documentan en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en los packs Saqr. El entorno exacto del conversor Marian no quedó registrado para estos artefactos; su identidad queda fijada por hashes SHA-256.

## Capacidades

- Traducción automática bidireccional inglés↔árabe (packs Saqr, CTranslate2 int8).
- Traducción automática bidireccional inglés↔urdu (packs quickmt, CTranslate2 int8).
- Generación de texto instructivo y conversacional en árabe mediante ALLaM-7B-Instruct-preview (pack legacy, deshabilitado en builds actuales de Falcon).
- Procesamiento de documentos local: Falcon descarga los modelos durante el setup y ejecuta el procesamiento en la máquina del usuario.
- Artefactos verificables: `manifest.json` registra revisión upstream exacta, tamaño y SHA-256 de cada fichero.
- Descarga pública sin necesidad de cuenta de Hugging Face.
- No se documentan tool calling, function calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Traducción de documentación técnica EN→AR en pipelines offline: el pack Saqr v1.4 en CTranslate2 int8 permite integrar traducción de alta calidad en herramientas de escritorio sin conexión, cargando los cinco ficheros del directorio `marian/en-ar/`.
- Localización de atención al cliente AR→EN: el pack Saqr v1.3 traduce mensajes entrantes en árabe a inglés para su enrutamiento o análisis, ejecutándose localmente y evitando enviar datos de clientes a servicios externos.
- Subtitulado y transcripción bilingüe EN↔UR: los packs quickmt permiten traducir subtítulos entre inglés y urdu dentro de una aplicación de escritorio, con modelos precompilados listos para CTranslate2.
- Procesamiento de documentos jurídicos o administrativos en árabe: el flujo de Falcon descarga los modelos en el setup y procesa los documentos en local, lo que encaja con requisitos de confidencialidad.
- Distribución de modelos en aplicaciones de escritorio: el repositorio sirve como ejemplo de empaquetado con hashes fijados, revisión inmutable y verificación de tamaño antes de cargar, replicable en otros productos.
- Generación de texto en árabe con ALLaM (solo en builds antiguas): el GGUF Q4_K_M permite ejecutar un modelo instructivo de 7B en llama.cpp para tareas conversacionales en árabe, aunque el pack está deshabilitado en las compilaciones actuales.
- Evaluación comparativa de traductores Marian: los pares Saqr afinados pueden compararse contra los OPUS-MT originales para medir la mejora del fine-tuning en dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- ALLaM-7B en Q4_K_M (GGUF): aproximadamente 4-5 GB de VRAM o RAM para inferencia; cabe en GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y en CPU mediante llama.cpp.
- Packs Marian en CTranslate2 int8: el tamaño del repo completo es de 6,5 GB, pero cada pack individual es mucho menor; la inferencia en CPU es viable y no requiere GPU dedicada.
- GPUs recomendadas: para ALLaM, cualquier GPU con 6 GB o más de VRAM en Q4_K_M; para los packs de traducción, CPU moderna o GPU con soporte CUDA para CTranslate2.
- Opciones de despliegue: llama.cpp para el GGUF de ALLaM; CTranslate2 para los packs Marian. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saqr v1.4 EN→AR (este repo) | No disponible | No disponible | Traducción EN→AR | Términos Saqr; upstream CC-BY-4.0 | Hugging Face, CTranslate2 int8 |
| Helsinki-NLP/opus-mt-tc-big-en-ar | No disponible | No disponible | Traducción EN→AR | CC-BY-4.0 | Hugging Face, Transformers |
| quickmt EN→UR (este repo) | No disponible | No disponible | Traducción EN→UR | CC-BY-4.0 | Hugging Face, CTranslate2 |
| ALLaM-7B-Instruct-preview (este repo) | 7B | No disponible | Generación instructiva en árabe | Apache-2.0 | Hugging Face, GGUF Q4_K_M |

## Limitaciones y advertencias

- No es un modelo único: no puede cargarse con `AutoModel.from_pretrained`; requiere seleccionar el pack y el runtime adecuados (llama.cpp o CTranslate2).
- El pack ALLaM está marcado como legacy y deshabilitado en las compilaciones actuales de Falcon; no debe asumirse su disponibilidad en producción.
- Los packs Saqr se rigen por términos propios del proyecto Saqr, no solo por la licencia upstream CC-BY-4.0; es necesario revisar `sources/saqr-v1-*-README.md` antes de uso comercial.
- El entorno exacto del conversor Marian no quedó registrado; la identidad de los artefactos depende únicamente de los hashes SHA-256.
- Debe usarse un commit SHA completo, no `main` ni tags mutables, y verificar tamaño y SHA-256 antes de cargar.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de calidad de traducción en la información disponible.
- La cobertura lingüística se limita a inglés, árabe y urdu; no hay soporte de otros idiomas.
- Las actualizaciones de modelos requieren recompilar la aplicación y aprobar explícitamente la release; subir ficheros nuevos al repo no actualiza una app ya instalada.
- El pack de OCR está en un repositorio separado (`anushkrishna/falcon-ocr-models`) y no forma parte de esta release de traducción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anushkrishna/falcon-models
- Mirror de modelos OCR: https://huggingface.co/anushkrishna/falcon-ocr-models
- Modelo base ALLaM: https://huggingface.co/humain-ai/ALLaM-7B-Instruct-preview
- Modelo base OPUS-MT EN→AR: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-en-ar
- Modelo base OPUS-MT AR→EN: https://huggingface.co/Helsinki-NLP/opus-mt-tc-big-ar-en
- Modelo base quickmt EN→UR: https://huggingface.co/quickmt/quickmt-en-ur
- Modelo base quickmt UR→EN: https://huggingface.co/quickmt/quickmt-ur-en
- Pack Saqr EN→AR: https://huggingface.co/anushkrishna/Saqr-v1-en-ar
- Pack Saqr AR→EN: https://huggingface.co/anushkrishna/Saqr-v1-ar-en
