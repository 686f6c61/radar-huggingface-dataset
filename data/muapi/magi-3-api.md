# Muapi/Magi-3-API

## Resumen
Magi-3-API es un repositorio de Hugging Face publicado por Muapi que actúa como punto de entrada comercial a Magi 3, un servicio de generación de vídeo a partir de texto (pipeline `text-to-video`) asociado al desarrollador Sand AI. No contiene pesos del modelo: la propia model card indica explícitamente que el repositorio no alberga pesos y que MuAPI es un servicio independiente, no la API oficial de Sand AI.

Su relevancia es de tipo operativo más que técnico: sirve como documentación y enlace para desarrolladores que quieran integrar Magi 3 mediante una clave de API gestionada por MuAPI, con endpoints y precios propios. El repositorio se publicó el 30 de diciembre de 2026, con licencia MIT y etiqueta de idioma inglés.

Al no distribuirse artefactos de modelo (sin safetensors, sin GGUF, sin ficha de arquitectura), prácticamente todos los datos técnicos del modelo subyacente quedan fuera de la información disponible en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se distribuyen pesos) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | no disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento
La information disponible no describe la arquitectura del modelo subyacente. El repositorio únicamente declara el pipeline `text-to-video` y la etiqueta `inference: false`, lo que confirma que la inferencia no se ejecuta desde estos artefactos. No hay detalles sobre tipo de red (difusión, transformer de vídeo, híbrido), número de parámetros, tokens de entrenamiento, composición del dataset ni uso de técnicas de alineación como RLHF o DPO.

El material apunta a que Magi 3 es un modelo de Sand AI al que MuAPI expone mediante API; cualquier detalle técnico habría que consultarlo en la documentación de Sand AI o en la página de MuAPI, no en este repositorio.

## Capacidades
- Generación de vídeo a partir de texto (text-to-video), según el pipeline declarado.
- Acceso por API gestionada: se requiere una clave de MuAPI para invocar el servicio.
- Integración programática mediante endpoints documentados en muapi.ai.
- Soporte declarado de inglés como único idioma.
- Compatibilidad de clave con Magi 2.5 en la misma cuenta de MuAPI, lo que permite usar ambos servicios con una única credencial.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Prototipado de generación de vídeo en productos web: un desarrollador puede obtener clips a partir de prompts en inglés llamando a los endpoints de MuAPI, sin tener que desplegar infraestructura de GPU propia.
- Pruebas de concepto de marketing y publicidad: generar variaciones de anuncios en vídeo para evaluar mensajes creativos antes de producir piezas finales.
- Generación de material para redes sociales: creación de clips cortos a partir de descripciones textuales en flujos editoriales semiautomáticos.
- Integración en pipelines de contenido: encadenar la API con herramientas de gestión de assets para producir vídeos preliminares y almacenarlos con metadatos de prompt.
- Evaluación comparativa de proveedores de vídeo generativo: usar la misma clave de MuAPI para comparar Magi 3 y Magi 2.5 en calidad, latencia y coste antes de decidir un proveedor.
- Demos y aplicaciones educativas: mostrar generación de vídeo texto-a-vídeo en talleres o pruebas internas sin instalar modelos localmente.
- Automatización de storyboards: generar planos preliminares a partir de guiones en inglés para revisiones tempranas con equipos de producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas de calidad de vídeo, FVD, CLIP score, latencia ni throughput.

## Requisitos de hardware
- VRAM para inferencia local: no disponible, porque el repositorio no contiene pesos ni instrucciones de despliegue local.
- GPU recomendadas: no disponible.
- Ejecución en GPU de consumo: no disponible; el acceso es exclusivamente vía API de MuAPI.
- Opciones de despliegue: no se contemplan vLLM, llama.cpp, Ollama ni TGI. El consumo se realiza mediante peticiones HTTP a los endpoints de MuAPI con una clave de acceso.
- Latencia y throughput: no disponibles en la información proporcionada; dependen del servicio gestionado por MuAPI.

## Comparativa con modelos similares

| Modelo | Tipo de acceso | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magi-3-API (Muapi) | API gestionada (MuAPI) | no disponible | no disponible | MIT | Hugging Face + muapi.ai |
| Magi-2.5-API (Muapi) | API gestionada (MuAPI), misma clave | no disponible | no disponible | no disponible | Hugging Face |
| Magi 3 oficial (Sand AI) | no disponible en esta ficha | no disponible | no disponible | no disponible | enlace a muapi.ai sin detalles oficiales |

No hay datos suficientes para comparar rendimiento ni calidad frente a otros modelos de text-to-video (por ejemplo, familia Wan, HunyuanVideo o similares), ya que no se aportan benchmarks ni especificaciones del modelo subyacente.

## Limitaciones y advertencias
- El repositorio no contiene pesos: no es posible ejecutar el modelo localmente ni auditarlo técnicamente a partir de este Hugging Face.
- MuAPI es un servicio independiente y no la API oficial de Sand AI; conviene verificar términos, disponibilidad y acuerdos de nivel de servicio en muapi.ai antes de usarlo en producción.
- Idioma declarado únicamente inglés: los prompts en castellano pueden degradar la calidad o no estar soportados.
- Licencia MIT aplicada al repositorio, pero no queda claro en la información disponible si cubre el uso comercial del servicio subyacente de Magi 3; hay que revisar los términos de MuAPI y de Sand AI.
- Sin benchmarks ni datos de arquitectura, no es posible justificar decisiones técnicas basadas en métricas objetivas.
- Riesgo de dependencia de proveedor: los endpoints, precios y modelos disponibles en MuAPI pueden cambiar sin aviso en este repositorio.
- No se documentan políticas sobre contenido generado, sesgos ni filtros de seguridad; en aplicaciones de vídeo generativo conviene aplicar controles propios.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Muapi/Magi-3-API
- Página de Magi 3 en MuAPI: https://muapi.ai/magi-3
- Obtención de clave de API: https://muapi.ai/access-keys
- Repositorio en GitHub: https://github.com/Anil-matcha/Magi-3-API
- Modelo relacionado, Magi 2.5 API: https://huggingface.co/Muapi/Magi-2.5-API
