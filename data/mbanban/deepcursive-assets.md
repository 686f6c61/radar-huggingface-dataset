# mbanban/deepcursive-assets

## Resumen

DeepCursive assets es un repositorio de recursos auxiliares publicado por el usuario mbanban (vinculado al proyecto DeepCursive, alojado en github.com/matejban/deepcursive). No contiene pesos de un modelo de lenguaje, sino un banco generico de simbolos manuscritos empaquetado en `deepcursive-generic-symbols.tar.gz` (aproximadamente 1,1 MB), construido a partir de simbolos aislados del conjunto MathWriting de Google. Lo descarga el script `./scripts/setup.sh` o el comando `deepcursive download-models` del proyecto, y cada archivo se verifica contra `SHA256SUMS.txt` antes de descomprimirse.

El problema que resuelve es practico: DeepCursive necesita un conjunto base de simbolos manuscritos (tinta digital) para alimentar su pipeline de reconocimiento de formulas, y este repositorio distribuye ese banco de forma separada de los pesos del modelo de formulas, que viven en otro repositorio (`mbanban/deepcursive-formula-m`). Es relevante para quien desee reproducir o auditar la instalacion del proyecto sin depender de descargas desde el codigo fuente.

El repositorio figura con 0 GB de tamano declarado, 0 descargas, 0 likes, pipeline no disponible y fecha de creacion el 28 de noviembre de 2026. No hay informacion sobre arquitectura, parametros ni contexto porque el artefacto no es un modelo, sino un archivo de datos de simbolos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (no es un modelo; es un archivo de datos) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (simbolos matematicos manuscritos) |
| Licencia | CC BY-NC-SA 4.0 (`license: other`, `license_name: cc-by-nc-sa-4.0`) |
| Formato de pesos | No disponible; el artefacto es un archivo comprimido `.tar.gz` con banco de simbolos e integridad verificada mediante `SHA256SUMS.txt` |

## Arquitectura y entrenamiento

No aplica: el repositorio no contiene un modelo entrenado ni especificaciones de arquitectura. El unico contenido es `deepcursive-generic-symbols.tar.gz`, un banco generico de simbolos manuscritos derivado de simbolos aislados del conjunto de datos MathWriting de Google, de aproximadamente 1,1 MB.

La unica garantia tecnica documentada es la verificacion de integridad: cada archivo se comprueba contra `SHA256SUMS.txt` antes de descomprimirlo. No se documentan datos de entrenamiento, procesado, composicion del dataset ni innovaciones tecnicas, ya que el artefacto son datos preprocesados y no un modelo.

## Capacidades

- Distribucion de un banco de simbolos manuscritos genericos para el pipeline de DeepCursive.
- Extraccion de simbolos aislados derivados de Google MathWriting.
- Verificacion criptografica de integridad (`SHA256SUMS.txt`) previa al desempaquetado.
- Integracion automatizada mediante el script `./scripts/setup.sh` o `deepcursive download-models`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes, porque no es un modelo.

## Casos de uso

- Reproduccion del entorno de DeepCursive: permite reconstruir la instalacion del proyecto descargando el banco de simbolos mediante `deepcursive download-models`.
- Auditoria de suministro de datos: las comprobaciones de `SHA256SUMS.txt` permiten verificar la integridad del archivo antes de usarlo en entornos controlados.
- Entrenamiento o evaluacion de reconocedores de escritura manuscrita: el banco de simbolos genericos sirve como conjunto base para modelos de reconocimiento de trazos o tinta digital.
- Reconocimiento de formulas matematicas manuscritas: el banco de simbolos se combina con los pesos del modelo de formulas alojados en `mbanban/deepcursive-formula-m`.
- Prototipado de pipelines de OCR de simbolos: al ser un artefacto pequeno (~1,1 MB), es rapido de descargar y probar en entornos de desarrollo.
- Integracion en contenedores o entornos sin acceso a descargas externas: el empaquetado en `.tar.gz` con suma SHA256 facilita su inclusion en imagenes reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no contiene un modelo evaluable y la model card no incluye metricas.

## Requisitos de hardware

- No aplica GPU: el artefacto es un archivo de datos de aproximadamente 1,1 MB comprimido.
- Almacenamiento requerido: unos pocos megabytes tras descomprimir.
- No requiere VRAM ni aceleradores; puede procesarse en CPU.
- No hay opciones de despliegue de inferencia (vLLM, llama.cpp, Ollama, TGI) porque no es un modelo.
- Distribucion: descarga directa desde Hugging Face o a traves del script de setup del proyecto DeepCursive.
- Latencia y throughput: no disponibles; irrelevant para un archivo de datos.

## Comparativa con modelos similares

No disponible. No se dispone de comparativa con otros bancos de simbolos manuscritos ni con modelos de reconocimiento de formulas en la informacion proporcionada.

| Modelo/artefacto | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|
| mbanban/deepcursive-assets | Banco de simbolos (.tar.gz) | CC BY-NC-SA 4.0 | Hugging Face | ~1,1 MB, derivado de MathWriting |
| mbanban/deepcursive-formula-m | Modelo de formulas | No disponible en esta ficha | Hugging Face | Referenciado en la model card como repositorio de pesos |

## Limitaciones y advertencias

- Licencia no comercial: CC BY-NC-SA 4.0 prohibe el uso comercial y exige compartir igual; imprescindible revisar antes de integrarlo en productos o servicios.
- Contenido derivado de Google MathWriting: el banco de simbolos hereda la licencia y las condiciones del conjunto original, lo que puede imponer atribucion adicional.
- No es un modelo: no se puede usar directamente para inferencia; requiere combinarse con el modelo de formulas del proyecto DeepCursive.
- Corpus limitado: construido a partir de simbolos aislados de MathWriting; no cubre escritura continua ni idiomas naturales, por lo que el sesgo y la cobertura dependen del dataset origen.
- Sin metricas ni evaluaciones publicadas en este repositorio.
- Repositorio con 0 descargas y 0 likes: el soporte y la trazabilidad de la comunidad son minimos.
- El tamano del repo figura como 0,0 GB, lo que puede deberse a la contabilizacion de LFS o a un archivo muy pequeno; verificar el contenido real al descargar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/mbanban/deepcursive-assets
- Repositorio de pesos del modelo de formulas: https://huggingface.co/mbanban/deepcursive-formula-m
- Proyecto DeepCursive (GitHub): https://github.com/matejban/deepcursive
