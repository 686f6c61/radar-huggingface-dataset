# CellScientist/CellScientist

## Resumen

CellScientist es un asistente de investigación para datos de célula única (single-cell) y ómica espacial (spatial omics), distribuido como paquete de software para Linux x86_64. El repositorio de Hugging Face no contiene un checkpoint entrenado nuevo: empaqueta el modelo de recuperación BGE-M3 de BAAI (MIT) junto con el software CellScientist, que se publica bajo la AI Scientist Source Code License. La versión distribuida es la release 0.4.0 R1.

El paquete se ofrece en dos ediciones: Lite (instalador de 51,3 MB que descarga BGE-M3 y scGPT en la instalación completa) y Standard (instalador de 1,42 GB que ya incluye los pesos de BGE-M3 y descarga scGPT, 207 MB). Ninguna de las dos incluye pesos de scGPT en el repositorio; estos se obtienen de WangLab durante la instalación. El repositorio ocupa 1,5 GB.

La relevancia es de tipo práctico: proporciona un entorno local (consola de terminal y Web Studio privado) para ejecutar flujos de análisis bioinformático asistidos por IA sobre datos propios, con verificación de hashes SHA-256 de los pesos y un modo de demostración sin descargas ni claves de API.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el componente de recuperación es BGE-M3, un modelo de embeddings basado en transformer encoder; el resto del sistema es software de orquestación) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la documentación y la interfaz son bilingües inglés/chino) |
| Licencia | AI Scientist Source Code License para el software; BGE-M3 bajo MIT; scGPT bajo sus propios términos |
| Formato de pesos | Pesos de BGE-M3 en el formato estándar de Hugging Face (safetensors); instaladores `.run` y archivo ZIP de código fuente |

## Arquitectura y entrenamiento

CellScientist no entrena un modelo propio. El componente de recuperación es BGE-M3 de BAAI, un modelo de embeddings multilingüe y multi-funcional (denso, disperso y multi-vector) que se usa sin modificar; el repositorio incluye sus pesos con la licencia MIT original. El componente de modelado de células es scGPT de WangLab, que se descarga aparte durante la instalación completa (2,48 GB en Lite, 207 MB en Standard) y no se redistribuye en el repositorio.

El resto del sistema es una capa de software: runtime de investigación, scripts de instalación con verificación SHA-256 contra revisiones fijadas, interfaz CLI y Web Studio con activos web precompilados, y un ejemplo docente basado en el dataset GSE60361. No se documentan datos de entrenamiento, número de tokens, ni procesos de RLHF/DPO, porque no hay un checkpoint nuevo entrenado para este repositorio.

## Capacidades

- Recuperación de información semántica sobre literatura y datos biomédicos mediante BGE-M3 (embeddings densos, dispersos y multi-vector).
- Análisis asistido de datos de célula única y ómica espacial a través del runtime de investigación y scGPT.
- Ejecución local de tareas de investigación en la máquina del usuario, con consola de terminal y espacio de trabajo web privado.
- Modo de demostración (tour) con progreso simulado, sin descargas de modelos, sin GPU y sin clave de API; en ese modo se deshabilitan subidas, cambios de configuración y trabajos reales.
- Ejecución de código generado por IA bajo la cuenta del usuario en tareas reales (con aviso explícito de riesgos y costes).
- Interfaz y documentación bilingües inglés/chino.
- No se documentan capacidades de generación de texto general, visión, audio ni tool calling fuera del flujo de investigación propio del software.

## Casos de uso

- Análisis exploratorio de datasets de célula única: el usuario carga sus datos en el Web Studio local y el sistema orquesta la recuperación de contexto con BGE-M3 y el modelado con scGPT, sin enviar los datos a servicios externos.
- Búsqueda semántica sobre literatura científica: BGE-M3 permite indexar y recuperar pasajes relevantes en múltiples idiomas, útil para fundamentar hipótesis antes de lanzar un análisis.
- Reproducción de flujos docentes: el ejemplo GSE60361 incluido en el instalador sirve para validar la instalación y aprender el flujo de trabajo antes de usar datos propios.
- Evaluación previa a la compra o despliegue: el modo tour permite probar la interfaz y el flujo completo sin descargar modelos ni consumir recursos de GPU.
- Entornos con requisitos de privacidad: al ejecutarse en local con verificación de hashes, encaja en instituciones que no pueden subir datos ómicos a la nube.
- Despliegue en servidores remotos: la documentación incluye instrucciones de túnel SSH para usar el Web Studio desde una máquina remota con enlace de acceso de un solo uso.
- Prototipado de pipelines de investigación asistidos por IA: el runtime puede ejecutar código generado, lo que permite iterar sobre análisis de expresión génica o mapas espaciales con supervisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Espacio en disco: 1 GiB libre para el modo tour en Lite, 4 GiB en Standard; al menos 30 GiB libres para la instalación completa.
- Sistema operativo: Linux x86_64 con glibc 2.31 o superior, Bash, curl y tar.
- Python: 3.11 (se descarga automáticamente si no está disponible).
- GPU: el instalador selecciona automáticamente variantes CPU o CUDA; no se especifican modelos de GPU concretos ni VRAM mínima.
- VRAM estimada: no disponible.
- Despliegue: instaladores `.run` propios (Lite y Standard) con CLI y Web Studio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Conectividad: la instalación completa requiere red para descargar dependencias de Python y el modelo scGPT desde WangLab.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CellScientist | Paquete de software + BGE-M3 + scGPT | No disponible | No disponible | AI Scientist Source Code License (software); MIT (BGE-M3) | Linux x86_64, repo HF de 1,5 GB |
| BAAI/bge-m3 | Modelo de embeddings | No disponible en esta ficha | No disponible en esta ficha | MIT | Hugging Face |
| scGPT (WangLab) | Modelo de célula única | No disponible en esta ficha | No disponible en esta ficha | Términos propios de WangLab | Hugging Face y GitHub |

La comparación directa con otros asistentes de investigación no está disponible en la información proporcionada; CellScientist se diferencia por ser una distribución de software local con verificación de integridad, no un checkpoint.

## Limitaciones y advertencias

- No es un modelo entrenado: no debe evaluarse como checkpoint de IA generativa; su valor está en el software de orquestación y en el empaquetado de BGE-M3.
- La licencia del software (AI Scientist Source Code License) es distinta de la MIT de BGE-M3 y de los términos de scGPT; hay que revisar las tres antes de uso comercial o de redistribución.
- La licencia exige declarar los manuscritos generados por IA según sus términos.
- Las tareas reales pueden ejecutar código generado bajo la cuenta del usuario y enviar contexto a proveedores configurados, con costes asociados; se recomienda usar datos autorizados y revisar las salidas.
- El modo tour deshabilita subidas, cambios de configuración y trabajos reales, por lo que no sirve para validar rendimiento real.
- Solo hay distribución para Linux x86_64; no se mencionan builds para macOS, Windows ni ARM.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática del sistema más allá de la interfaz bilingüe.
- La instalación completa requiere al menos 30 GiB libres y conexión a red; el instalador Lite descarga 2,48 GB de modelos durante el setup.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CellScientist/CellScientist
- Space con tour bilingüe: https://huggingface.co/spaces/CellScientist/CellScientist
- Proyecto: https://cellscientist.github.io/
- Guía de software: https://cellscientist.github.io/software.html
- Preprint: https://huggingface.co/CellScientist/CellScientist/resolve/main/CellScientist.pdf
- Código de investigación: https://github.com/CellScientist/CellScientist
- Licencia: https://huggingface.co/CellScientist/CellScientist/blob/main/LICENSE
- Procedencia y hashes de pesos: https://huggingface.co/CellScientist/CellScientist/blob/main/WEIGHTS.md
- Licencia de BGE-M3: https://huggingface.co/CellScientist/CellScientist/blob/main/BGE-M3-LICENSE.txt
- Checksums: https://huggingface.co/CellScientist/CellScientist/blob/main/SHA256SUMS
- Avisos de dependencias web: https://huggingface.co/CellScientist/CellScientist/blob/main/THIRD_PARTY.txt
- BGE-M3 (BAAI): https://huggingface.co/BAAI/bge-m3
- scGPT (WangLab): https://github.com/bowang-lab/scGPT
- Pesos scGPT human: https://huggingface.co/wanglab/scGPT-human
- Dataset GSE60361: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE60361
- Tectonic: https://github.com/tectonic-typesetting/tectonic
