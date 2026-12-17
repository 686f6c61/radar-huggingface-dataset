# alessandromacaluso/ALMA-catalog

## Resumen

ALMA-catalog no es un modelo de lenguaje, sino un repositorio de datos que actúa como catálogo firmado de la familia de modelos ALMA, consumido por el lanzador de escritorio ALMA Hub. El repositorio contiene un fichero `catalog.json` que enumera los módulos disponibles junto con el hash SHA-256 del manifiesto de cada módulo, y un fichero `catalog.json.sig` con la firma ed25519 del catálogo. ALMA Hub incorpora la clave pública correspondiente y rechaza cualquier catálogo sin firmar o modificado, lo que aporta integridad y autenticidad en la distribución de los módulos.

El autor es Alessandro Macaluso y el repositorio se publica bajo licencia Apache 2.0. No se trata de pesos de un modelo ni de una arquitectura de red neuronal: no hay parámetros, contexto, tokenizador ni capacidades de inferencia asociadas. Su relevancia radica en el mecanismo de verificación criptográfica que permite a ALMA Hub validar de forma determinista qué módulos de la familia ALMA están autorizados y sin alteraciones.

Dado que la información disponible describe únicamente un catálogo firmado, los apartados de arquitectura, capacidades, benchmarks y requisitos de hardware de un modelo de IA no aplican y se documentan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un catalogo firmado de modulos) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (ficheros `catalog.json` y `catalog.json.sig`) |

## Arquitectura y entrenamiento

No procede. El repositorio no contiene un modelo entrenado ni pesos. Su contenido son dos artefactos: `catalog.json`, que lista los módulos de la familia ALMA con el SHA-256 del manifiesto de cada uno, y `catalog.json.sig`, que es una firma ed25519 del propio `catalog.json`. ALMA Hub verifica la firma con la clave pública embebida en la aplicación y rechaza catálogos no firmados o alterados.

El mecanismo de seguridad se apoya en dos capas: la firma ed25519 garantiza autenticidad e integridad del catálogo completo, y los hashes SHA-256 por módulo permiten verificar individualmente el manifiesto de cada módulo descargado. No se dispone de información sobre cómo se generan los módulos, su entrenamiento ni su composición.

## Capacidades

- Verificación de integridad de catálogo mediante firma ed25519.
- Verificación por módulo mediante SHA-256 del manifiesto.
- Distribución controlada de módulos a través del lanzador ALMA Hub.
- Rechazo automático de catálogos sin firmar o modificados.
- No ofrece generación de texto, razonamiento, código, visión ni tool calling, al no ser un modelo de IA.

## Casos de uso

- Distribución verificada de módulos ALMA: ALMA Hub descarga `catalog.json`, valida la firma ed25519 con la clave pública embebida y solo entonces presenta los módulos disponibles al usuario.
- Cadena de suministro de software: el catálogo actúa como lista blanca firmada; cualquier módulo cuyo manifiesto no coincida con el SHA-256 publicado se descarta antes de su instalación.
- Auditoría de versiones: los hashes SHA-256 por módulo permiten registrar y comparar qué versión exacta de cada manifiesto se distribuyó en un momento dado.
- Reproducibilidad de entornos: al fijar el catálogo a una firma concreta, se puede reproducir el mismo conjunto de módulos en distintas máquinas.
- Detección de manipulación en tránsito: si un intermediario altera `catalog.json`, la verificación de firma falla y ALMA Hub rechaza el catálogo.
- Integración en pipelines de despliegue: un paso de CI puede comprobar la firma y los hashes antes de empaquetar módulos ALMA en una imagen o instalador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al no tratarse de un modelo de IA, no hay métricas de MMLU, HumanEval, GSM8K ni similares aplicables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay inferencia de modelo).
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: no aplica.
- Opciones de despliegue: consumo mediante el lanzador de escritorio ALMA Hub, que lee `catalog.json` y valida `catalog.json.sig`.
- Latencia y throughput: no disponible; la verificación ed25519 y el cálculo de SHA-256 son operaciones de coste despreciable, pero no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. No se conocen catálogos firmados comparables en la información proporcionada, y el repositorio no es comparable con modelos de lenguaje por su naturaleza.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto ni ofrece capacidades de inferencia.
- La seguridad depende de que la clave pública embebida en ALMA Hub no se vea comprometida; si se filtra la clave privada, un atacante podría firmar catálogos fraudulentos.
- Los hashes SHA-256 solo garantizan integridad respecto al catálogo firmado; no validan la calidad ni la seguridad del contenido de los módulos.
- No se documenta el proceso de generación de los módulos ni su procedencia.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los módulos referenciados.
- El repositorio no registra descargas ni likes, y no hay información sobre mantenimiento o soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/alessandromacaluso/ALMA-catalog
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
