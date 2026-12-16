# Huiginn/osintbot-template

## Resumen

`Huiginn/osintbot-template` no es un modelo de lenguaje, sino un repositorio de plantilla que aloja el paquete de línea de comandos `osintbot` (versión 0.1.2 de la CLI `osint`), un conjunto de utilidades para investigación OSINT desde la terminal. El autor es Tôn Thất Bảo Toàn y el repositorio se publica bajo licencia MIT. Las "habilidades de investigación" (skills) no se incluyen aquí: según la model card, se distribuyen con la plantilla de bot OSINTBot Grok Bot y residen en la biblioteca de skills del bot.

El repositorio ocupa 0,0 GB y contiene únicamente el código y los instaladores de la CLI (Windows, Linux y macOS), sin pesos de modelo. La única pieza de aprendizaje automático que puede descargarse de forma opcional es un modelo de geolocalización por imagen (`osv5m/baseline` con backbone DataComp) que se instala mediante un script aparte y se ejecuta en CPU.

Su relevancia es acotada: no compite en la categoría de modelos generativos, sino que sirve como utilidad de apoyo en flujos de investigación (metadatos EXIF, análisis de error de nivel de error, expansión de URL, Wayback, recolección de URLs, geolocalización aproximada). Para desarrolladores e investigadores, es un ejemplo de empaquetado reproducible con verificación SHA-256 y de integración de un pequeño modelo de visión en una herramienta CLI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de lenguaje; la CLI es Python 3.11+ y el modelo opcional de geolocalización es un baseline de visión sobre backbone DataComp) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (el wrapper `osint`; las licencias upstream se listan en `NOTICE.md` dentro del zip) |
| Formato de pesos | no disponible (el repo no contiene pesos; el modelo opcional `osv5m/baseline` se descarga en tiempo de instalación) |

## Arquitectura y entrenamiento

No hay arquitectura de modelo que describir en este repositorio. La CLI `osint` es un envoltorio en Python que orquesta herramientas externas: ExifTool 13.64 (fijado por SHA-256), APIs oficiales de Wayback CDX, Common Crawl Index y AlienVault OTX, y utilidades locales como `unfurl` y `suncalc`. El instalador crea un entorno virtual, instala paquetes Python con versiones fijadas y valida los digests de `checksums.txt`, deteniéndose si hay discrepancias.

El único componente de aprendizaje automático es `osint geolocate`, que no viene dentro del zip. Se instala con `scripts/install_geolocate.ps1` (Windows) o `scripts/install_geolocate.sh` (Linux/macOS): instala PyTorch para CPU en el mismo `.venv`, descarga el código fuente fijado de `osv5m` (commit `4e6075387ecde4255410785ffb83830c9aa099f6`) y los pesos MIT de `osv5m/baseline` más el backbone DataComp en `vendor/`. Requiere unos 5 GB de espacio libre (pesos de aproximadamente 1,21 GiB + 1,59 GiB, más PyTorch). No se dispone de datos de entrenamiento, número de tokens ni proceso de ajuste (RLHF/DPO) del modelo de geolocalización.

## Capacidades

- Análisis de metadatos EXIF de imágenes (`osint exif`).
- Análisis de error de nivel de error (ELA) para detectar edición de imágenes (`osint ela`).
- Expansión local de URLs (`osint unfurl`), sin consultas remotas.
- Cálculo solar a partir de latitud, longitud y marca temporal ISO 8601 con zona horaria (`osint suncalc`).
- Consulta a la API oficial de Wayback Machine (`osint wayback`).
- Recolección de URLs conocidas desde Wayback CDX, Common Crawl Index y AlienVault OTX `url_list`, con timeouts, límites de líneas y tiempo total, tolerancia a fallos por fuente y deduplicación (`osint urls`).
- Geolocalización aproximada por imagen en CPU (`osint geolocate`), con latitud/longitud, predicciones ordenadas y nombre de lugar más cercano si está instalado `reverse_geocoder` offline; no llama a Nominatim ni a servicios de mapas en línea.
- Búsqueda inversa de imágenes mediante APIs oficiales con clave propia (`osint reverse`): Google Cloud Vision Web Detection por defecto si `GOOGLE_CLOUD_VISION_API_KEY` está definida; TinEye y Yandex solo si se nombran en `--providers` y las claves existen.
- Verificación de versiones instaladas (`osint versions`).
- No incluye: skills de investigación, pesos del modelo de geolocalización, claves de API ni cuentas.

## Casos de uso

- Verificación de procedencia de fotografías en investigaciones periodísticas: `osint exif` extrae metadatos y `osint ela` genera un mapa de error de nivel de error para detectar manipulación antes de publicar una imagen.
- Reconstrucción de cadenas de redirecciones y parámetros de campaña: `osint unfurl` expande URLs localmente sin filtraciones de red, útil para analizar enlaces sospechosos en entornos aislados.
- Análisis temporal y geográfico de una imagen: `osint suncalc` calcula la posición solar para una coordenada y hora dadas, lo que permite contrastar sombras o iluminación con la supuesta fecha de captura.
- Búsqueda de rastros históricos de un dominio: `osint wayback` consulta la API oficial de Internet Archive para localizar versiones archivadas de una página.
- Enumeración de URLs asociadas a un dominio: `osint urls` combina Wayback CDX, Common Crawl y AlienVault OTX con límites de tiempo y deduplicación, adecuado para construir listas de endpoints en tareas de reconocimiento autorizado.
- Geolocalización aproximada offline de una foto: `osint geolocate` ejecuta el baseline `osv5m` en CPU y devuelve coordenadas y lugar más cercano sin enviar la imagen a servicios externos, útil en contextos con restricciones de privacidad.
- Búsqueda inversa con proveedores oficiales: `osint reverse` consulta Google Cloud Vision, TinEye o Yandex solo si el usuario aporta sus propias claves y acepta los términos del proveedor, lo que permite flujos de verificación de imágenes con trazabilidad.
- Integración en pipelines de CI o scripts de análisis: la CLI expone salida JSON (`--json`, `-o`) y códigos de salida controlados, lo que facilita su encadenamiento con otras herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- La CLI base no requiere GPU: Python 3.11+, Perl, curl y tar en Linux/macOS; en Windows, PowerShell con el instalador `install.ps1`.
- `osint geolocate` funciona en CPU con PyTorch CPU; requiere aproximadamente 5 GB de espacio libre en disco para pesos y dependencias.
- No se especifican requisitos de VRAM ni GPU recomendadas porque el modelo opcional está pensado para ejecutarse en CPU.
- No se documentan latencia ni throughput del modelo de geolocalización.
- Despliegue: instalación local mediante los scripts incluidos; no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo de lenguaje servido por esos motores.
- Verificación de integridad: SHA-256 del zip `osintbot-0.1.2.zip` = `f65a3f3c22d38db14053bd7367bb4ba63a2ef35994d4b19874612c4bb8259813`.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo de lenguaje ni un modelo de visión comparable a otros de su categoría; es una plantilla de CLI OSINT. Como referencia de herramientas del mismo ámbito podrían citarse suites OSINT genéricas, pero la información proporcionada no incluye comparaciones ni datos de rendimiento frente a ellas.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo ni skills de investigación; quien espere un modelo listo para inferencia no lo encontrará aquí.
- La geolocalización es aproximada y debe tratarse solo como pista regional ("region clue"), no como ubicación exacta.
- `osint reverse` no scrapea páginas web de búsqueda inversa, no usa navegador y no incluye `gau`; depende de claves de API propias y de aceptar los términos de cada proveedor.
- Si falta una clave de API, el comando informa de la variable ausente y termina sin subir la imagen ni registrarse.
- Uso ético y legal: solo fuentes públicas, cumplimiento de la normativa de protección de datos del país del usuario, prohibición de doxxing a particulares, de datos filtrados o robados y de inicios de sesión falsos.
- No pegar contraseñas, claves de API ni tokens en chats o en archivos que se vayan a compartir.
- En Windows, al invocar URLs con `&` desde `cmd.exe` hay que entrecomillarlas.
- `suncalc --when` exige una marca ISO 8601 con desplazamiento de zona horaria (`Z` aceptado).
- La versión 0.1.4 eliminó del repositorio las skills y la descripción del bot que sí estaban en 0.1.3; el paquete de la CLI sigue siendo la versión 0.1.2.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Huiginn/osintbot-template
- Descarga directa de la CLI: https://huggingface.co/Huiginn/osintbot-template/resolve/main/cli/osintbot-0.1.2.zip
- Digest SHA-256 de la CLI: https://huggingface.co/Huiginn/osintbot-template/resolve/main/cli/osintbot-0.1.2.zip.sha256
- Fuente del modelo opcional de geolocalización `osv5m` (commit fijado `4e6075387ecde4255410785ffb83830c9aa099f6`): no se proporciona URL en la información disponible.
