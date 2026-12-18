# local-factories/runtime-tools

## Resumen

`local-factories/runtime-tools` no es un modelo de inteligencia artificial, sino un repositorio de espejo (mirror) alojado en Hugging Face que redistribuye copias sin modificar de herramientas de ejecución para Windows publicadas por sus desarrolladores originales. El repositorio lo mantiene la cuenta `local-factories` y agrupa en una única página cinco carpetas con binarios e instaladores de terceros: `uv` 0.12.10, `llama.cpp` build b11215, Python 3.12.10, 7-Zip 26.06 y ComfyUI 0.47.0.

El propósito declarado es servir como espejo de descarga: cada fichero es byte a byte idéntico al publicado por su autor (mismo SHA-256) y no se ha reentrenado, convertido ni editado nada. La licencia es "per-folder", es decir, cada carpeta conserva la licencia de su creador original (MIT/Apache-2.0, MIT, PSF-2.0, LGPL y GPL-3.0 respectivamente), y el repositorio no está afiliado ni patrocinado por ninguno de ellos.

Su relevancia es práctica para desarrolladores que despliegan stacks locales de IA en Windows: concentra en un solo lugar las dependencias de runtime (gestor de paquetes Python, motor de inferencia GGUF, intérprete de Python, descompresor y frontend de difusión) sin necesidad de rastrear múltiples releases. No contiene pesos de modelos ni código propio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un repositorio de binarios) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | per-folder (cada carpeta mantiene la licencia de su autor original) |
| Formato de pesos | no disponible (contiene binarios, instaladores y archivos comprimidos) |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene ningún modelo entrenado. Su contenido son artefactos de software empaquetados por carpeta, cada uno con su licencia y, en varios casos, con el código fuente correspondiente incluido para cumplir con las obligaciones de licencias copyleft.

El detalle de las carpetas es el siguiente:

| Carpeta | Origen | Autor | Licencia |
|---|---|---|---|
| `uv-0.12.10/` | `uv-x86_64-pc-windows-msvc.zip` del release 0.12.10 de astral-sh/uv | Astral Software Inc. | MIT OR Apache-2.0 |
| `llama.cpp-b11215/` | builds oficiales de Windows (CPU, Vulkan, CUDA 12.4, CUDA 13.4) del release b11215 de ggml-org/llama.cpp | autores de ggml | MIT |
| `python-3.12.10/` | instalador de Windows (64 bits) de Python 3.12.10 | Python Software Foundation | PSF-2.0 |
| `7zip-26.06/` | `7zr.exe` del release 26.06 de ip7z/7zip, más el archivo de fuentes `7z2606-src.7z` | Igor Pavlov (7-Zip) | GNU LGPL (con partes BSD-3-Clause y restricción unRAR) |
| `comfyui-0.47.0/` | `ComfyUI_windows_portable_nvidia.7z` del release v0.47.0 de Comfy-Org/ComfyUI, más el archivo de fuentes `ComfyUI-0.47.0.tar.gz` | comfyanonymous, Comfy Org y colaboradores | GPL-3.0 (el paquete incluye otro software con sus propias licencias) |

La carpeta `llama.cpp-b11215/` contiene solo los binarios del programa; los archivos separados de runtime CUDA de ese release no están incluidos. Cada carpeta incluye su texto de licencia (`LICENSE-MIT`, `LICENSE-APACHE`, `LICENSE`, `License.txt`, `NOTICE`, `SOURCE.md`).

## Capacidades

- Redistribución de binarios de terceros sin modificar, verificables por SHA-256.
- Agrupación de dependencias de runtime para despliegues locales de IA en Windows.
- Inclusión de código fuente en las carpetas con licencias copyleft (7-Zip y ComfyUI) para cumplir con la distribución de la Corresponding Source.
- No ofrece generación de texto, razonamiento, código, visión ni ninguna capacidad de modelo.
- No soporta tool calling, agentes ni capacidades multilingües propias.

## Casos de uso

- Despliegue de inferencia GGUF en Windows: la carpeta `llama.cpp-b11215/` proporciona builds oficiales para CPU, Vulkan y CUDA (12.4 y 13.4), lo que permite ejecutar modelos cuantizados en GGUF sin compilar desde fuente.
- Instalación reproducible de Python en entornos de investigación: el instalador oficial de Python 3.12.10 permite fijar una versión exacta del intérprete en estaciones de trabajo Windows.
- Gestión rápida de dependencias Python: `uv` 0.12.10 sirve para resolver e instalar paquetes con mayor velocidad que pip en proyectos de ML.
- Generación de imágenes local: `comfyui-0.47.0/` incluye el paquete portable con soporte NVIDIA, útil para montar un frontend de difusión en Windows sin configurar el entorno manualmente.
- Descompresión de archivos en entornos restringidos: `7zr.exe` permite extraer archivos 7z sin instalación completa de 7-Zip.
- Verificación de integridad y auditoría de licencias: al conservar los textos de licencia y el código fuente en las carpetas copyleft, el repositorio facilita revisiones de cumplimiento antes de distribuir un stack interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No aplica a un modelo de IA; los requisitos dependen de la herramienta concreta que se ejecute.
- `llama.cpp-b11215/`: los builds CUDA 12.4 y 13.4 requieren GPU NVIDIA con drivers compatibles; los builds CPU y Vulkan funcionan sin GPU dedicada. La VRAM necesaria depende del modelo GGUF que se cargue, no del binario.
- `comfyui-0.47.0/`: el paquete portable está orientado a GPU NVIDIA; el consumo de VRAM depende de los modelos de difusión que se usen.
- `uv`, `python-3.12.10` y `7zip-26.06`: funcionan en CPU sin requisitos de GPU.
- Opciones de despliegue: los binarios de `llama.cpp` permiten servir modelos GGUF localmente; ComfyUI actúa como frontend de generación de imágenes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: el repositorio no es un modelo de IA, por lo que no existe una categoría de modelos comparables. Como referencia de su función, podría compararse con otros espejos de binarios o con las páginas oficiales de release de cada proyecto (astral-sh/uv, ggml-org/llama.cpp, python.org, ip7z/7zip y Comfy-Org/ComfyUI), pero no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: no debe evaluarse ni usarse como tal en pipelines de inferencia.
- El repositorio no está afiliado, patrocinado ni respaldado por los autores originales de las herramientas.
- Los ficheros se ofrecen "AS IS", sin garantía de ningún tipo.
- Las licencias son heterogéneas: ComfyUI es GPL-3.0 y 7-Zip es LGPL con restricción unRAR, lo que impone obligaciones si se redistribuye o se integra en productos.
- Los binarios son exclusivamente para Windows (salvo matices de `llama.cpp`, que incluye builds CPU, Vulkan y CUDA para Windows).
- No se incluyen los archivos de runtime CUDA separados del release de `llama.cpp`, por lo que puede ser necesario descargarlos aparte.
- Al ser un espejo de terceros, la confianza depende de la verificación de los SHA-256 frente a los releases oficiales.
- No hay datos de idiomas, benchmarks ni rendimiento porque no aplican a este tipo de repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/local-factories/runtime-tools
- Licencias del repositorio: https://huggingface.co/local-factories/runtime-tools/blob/main/LICENSES.md
- astral-sh/uv: https://github.com/astral-sh/uv
- ggml-org/llama.cpp: https://github.com/ggml-org/llama.cpp
- Python (descargas oficiales): https://www.python.org/downloads/
- ip7z/7zip: https://github.com/ip7z/7zip
- Comfy-Org/ComfyUI: https://github.com/Comfy-Org/ComfyUI
