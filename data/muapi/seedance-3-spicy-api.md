# Muapi/Seedance-3-Spicy-API

## Resumen
Repositorio de Hugging Face que no contiene los pesos de un modelo, sino un punto de acceso indirecto de la API de terceros MuAPI al servicio Seedance 3 Spicy, orientado a generación de vídeo a partir de texto (pipeline `text-to-video`). El autor del repositorio es Muapi, un servicio independiente que declara explícitamente no ser la API oficial de ByteDance, pese a las etiquetas que asocian el modelo a ByteDance.

El modelo subyacente es Seedance 3 Spicy, identificado por las etiquetas como modelo de text-to-video de ByteDance, pero el repositorio no incluye ponderaciones, tokenizadores ni archivos de configuración, y la model card indica el campo `inference: false`, lo que impide realizar inferencia local. La utilidad del recurso es administrativa y de descubrimiento: enlaza a la página del servicio en MuAPI y a la obtención de claves de acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (repositorio sin pesos) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (según metadatos) |
| Licencia | MIT (declarada en metadatos) |
| Formato de pesos | no disponible: no se publican pesos |

Datos adicionales del repositorio:

| Campo | Valor |
|---|---|
| ID de Hugging Face | Muapi/Seedance-3-Spicy-API |
| Autor | Muapi |
| Pipeline | text-to-video |
| Inferencia alojada habilitada | false |
| Descargas | 0 |
| Likes | 0 |
| Fecha de creación | 2026-12-30T12:51:21.000Z |
| Última actualización | 2026-12-30T12:51:23.000Z |
| Región | us |

## Arquitectura y entrenamiento
La información proporcionada no incluye datos sobre la arquitectura del modelo subyacente Seedance 3 Spicy: no se indica si emplea un transformer, un modelo de difusión, un híbrido o mecanismos de atención lineal, ni se detalla el número de parámetros, la resolución de vídeo soportada, la duración máxima de los clips o el tipo de códec generado.

Tampoco se publican datos sobre el proceso de entrenamiento: número de tokens, composición del corpus, uso de RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención eficiente. La model card se limita a remitir a la página de MuAPI para el acceso al servicio y aclarar que ByteDance no respalda el repositorio.

## Capacidades
- Generación de vídeo a partir de texto (pipeline declarado como `text-to-video`), accesible únicamente a través del servicio de pago de MuAPI.
- Enlace a una variante relacionada, Seedance 2.6 Spicy, que según la model card comparte la misma clave de API en MuAPI y dispone de sus propios puntos de acceso, precios y ejemplos.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni razonamiento multi-paso.
- Soporte multilingüe: los metadatos solo declaran inglés (`en`); no hay evidencia de otras lenguas.
- No se mencionan modos especiales (thinking, audio, control por vídeo de referencia, extensión de clips) en la información disponible.

## Casos de uso
- Generación de clips publicitarios breves: el servicio permite obtener piezas de vídeo a partir de descripciones textuales sin gestionar infraestructura GPU propia, lo que simplifica prototipos de campañas ante clientes.
- Pruebas de concepto en I+D multimedia: un equipo puede evaluar la calidad del modelo comparando prompts mediante la API antes de decidir si integra un generador de vídeo en su producto.
- Creación de material gráfico para presentaciones: generar fondos animados o cortinillas de apertura a partir de prompts en inglés, evitando suscripciones a suites de edición.
- Educación y formación en línea: producir microclips ilustrativos de conceptos abstractos cuando no se dispone de material de archivo licenciado.
- Segmentos de vídeo para redes sociales: obtener piezas cortas con coherencia de estilo descrita en el prompt y publicarlas en formatos verticales, siempre que la política de uso del proveedor lo permita.
- Banco de material en prototipos de aplicaciones: poblar una galería de demostración con clips generados por texto mientras se desarrolla la lógica de negocio, previa comprobación de los términos de uso comercial del servicio.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM local: no aplica, el repositorio no contiene pesos y la model card marca `inference: false`; la generación se realiza en los servidores de MuAPI.
- GPU recomendadas: no disponible; no se especifican requisitos de hardware del lado del proveedor.
- Ejecución en GPU de consumo: no es posible con este repositorio, ya que no hay artefactos descargables (safetensors, GGUF u otros).
- Opciones de despliegue: el único acceso descrito es mediante la API de MuAPI; vLLM, llama.cpp, Ollama, TGI u otros motores no son aplicables a un servicio propietario sin pesos.
- Latencia y throughput: no disponibles; no se incluyen medidas ni límites de peticiones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Seedance 3 Spicy (vía MuAPI) | no disponible | no disponible | no disponible | MIT según metadatos del repositorio | Solo API de terceros; sin pesos |
| Seedance 2.6 Spicy (vía MuAPI) | no disponible | no disponible | no disponible | no disponible | Misma clave de API en MuAPI |
| Modelos text-to-video open weights (categoría general) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de parámetros, contexto, benchmarks ni licencia de los modelos alternativos; la comparativa queda limitada a la diferencia operativa de acceso (API de pago frente a ejecución local con pesos abiertos).

## Limitaciones y advertencias
- El repositorio no contiene pesos ni código ejecutable; no es un modelo descargable a pesar de residir en Hugging Face.
- La model card advierte de forma explícita que MuAPI es un servicio independiente y no la API oficial de ByteDance; las etiquetas `bytedance` no implican respaldo ni soporte oficial.
- La licencia MIT declarada en los metadatos del repositorio cubre, en su caso, el contenido del repositorio; no queda documentado en la información disponible que los términos del servicio de MuAPI ni las condiciones de uso del modelo subyacente sean compatibles con uso comercial.
- Idiomas: los metadatos solo declaran inglés, por lo que los resultados con prompts en castellano no están garantizados.
- Riesgo de alucinación y de artefactos visuales: no evaluado en la información disponible.
- Sesgos y usos problemáticos: no documentados; el sufijo "Spicy" del modelo no viene acompanado de una descripción en la model card, por lo que conviene revisar la política de contenido del proveedor antes de utilizarlo.
- Cero descargas y cero likes a la fecha de captura; el repositorio es reciente y no hay evidencia de uso en producción.
- Sin datos de precios, cuotas, latencias, residencia de datos ni política de privacidad del servicio en la información proporcionada.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Muapi/Seedance-3-Spicy-API
- Página del servicio Seedance 3 Spicy en MuAPI: https://muapi.ai/seedance-3-spicy
- Obtención de clave de API de MuAPI: https://muapi.ai/access-keys
- Repositorio de la variante relacionada Seedance 2.6 Spicy: https://huggingface.co/Muapi/Seedance-2.6-Spicy-API
- Paper, blog oficial y repositorio de código: no disponibles en la información proporcionada.
