# gravion-ux/gravion-translate

## Resumen

Gravion Translate es un modulo de traduccion desarrollado por Priyanshu Kumar Thakur dentro de la plataforma Gravion AI, un conjunto modular de 19 modelos propios. El modelo se presenta como un clasificador disperso de n-gramas con 36.192 parametros, entrenado exclusivamente sobre un corpus semilla propio de 192 ejemplos y 48 clases de respuesta, y esta disenado para ejecutarse en CPU de forma totalmente offline, sin necesidad de clave de API ni conexion de red.

A pesar de anunciar una ventana de contexto de 131.072 tokens, el modelo no es un transformer generativo de gran escala: la model card describe un clasificador de n-gramas dispersos con pesos cuantizados almacenados, complementado por un phrasebook (libro de frases) propiedad de Gravion que constituye la ruta real de traduccion offline. Cuando el texto de entrada no aparece en el phrasebook ni hay una coincidencia entrenada con confianza suficiente, el sistema aplica un fallback determinista y marca el texto en lugar de intentar adivinarlo.

Su relevancia practica es limitada pero concreta: sirve como modulo de traduccion ligero, determinista y auditable para entornos sin conectividad o con requisitos estrictos de privacidad, integrado en el ecosistema Gravion AI. La licencia MIT y la ausencia de dependencias de red lo hacen facil de empaquetar, aunque su cobertura linguistica y su calidad quedan acotadas por el tamano del corpus semilla y del phrasebook.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador disperso de n-gramas (sparse n-gram classifier) con pesos cuantizados; no es un transformer generativo |
| Parametros totales | 36.192 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 131.072 tokens (segun model card) |
| Tipos de cuantizacion | Pesos cuantizados almacenados (esquema concreto no disponible) |
| Idiomas soportados | No disponible (la model card no enumera pares de idiomas) |
| Licencia | MIT |
| Formato de pesos | No disponible (pesos cuantizados locales; formato de fichero no especificado) |

## Arquitectura y entrenamiento

La arquitectura es un clasificador disperso de n-gramas con 36.192 parametros contados a partir de los pesos cuantizados almacenados. No se trata de una red neuronal profunda ni de un modelo de lenguaje: el componente entrenado actua como clasificador sobre 48 clases de respuesta, y la traduccion efectiva se resuelve mediante un phrasebook propio de Gravion junto con un mecanismo de fallback determinista cuando no hay coincidencia fiable.

El entrenamiento se realizo unicamente con el corpus semilla Gravion Translate, compuesto por 192 ejemplos. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF, DPO o ajuste supervisado adicional. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal; la unica caracteristica destacable es el diseno offline con marcado explicito de texto no cubierto en lugar de generacion especulativa.

## Capacidades

- Traduccion basada en phrasebook: traduce las entradas incluidas en el libro de frases propio de Gravion.
- Clasificacion de n-gramas: asigna las entradas a una de las 48 clases de respuesta entrenadas.
- Fallback determinista: cuando no hay coincidencia entrenada con confianza, marca el texto en lugar de inventar una traduccion.
- Ejecucion en CPU: funciona sin GPU, sin conexion de red y sin clave de API para el modulo local.
- Operacion offline: apta para entornos aislados o air-gapped.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues generales: no disponible; la cobertura depende del phrasebook y del corpus semilla.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Traduccion de cadenas fijas en aplicaciones: para menus, mensajes de interfaz o avisos ya incluidos en el phrasebook, el modulo devuelve traducciones deterministas sin llamadas de red, lo que simplifica el empaquetado y la auditoria.
- Entornos air-gapped o con requisitos de privacidad estrictos: al ejecutarse en CPU y sin conexion, permite traducir texto cubierto sin que los datos salgan del equipo, adecuado para sectores regulados.
- Preprocesado y enrutado en pipelines: el clasificador de 48 clases puede usarse para etiquetar entradas y decidir si se envian a un traductor mayor o se responden localmente.
- Prototipado rapido de asistentes multilingues: sirve como capa de traduccion de respaldo en demos donde no se quiere depender de APIs externas ni de claves.
- Educacion y entornos con hardware limitado: al requerir solo CPU y 36.192 parametros, puede desplegarse en portatiles, Raspberry Pi o contenedores minimos.
- Control de calidad y trazabilidad: el marcado explicito del texto no cubierto facilita detectar huecos de cobertura antes de publicar una aplicacion en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo esta disenado para CPU.
- GPU recomendadas: no aplica; no requiere GPU.
- Compatibilidad con GPU consumer: no aplica, aunque podria ejecutarse en cualquier GPU si el runtime lo permite, sin beneficio claro.
- Opciones de despliegue: modulo local de Gravion AI; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; al ser un clasificador de n-gramas con 36.192 parametros se espera una latencia muy baja en CPU, pero no se aportan cifras.
- Almacenamiento: muy reducido, al tratarse de pesos cuantizados de decenas de miles de parametros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gravion Translate | 36.192 | 131.072 tokens (segun model card) | Clasificador de n-gramas + phrasebook offline | MIT | Hugging Face (gravion-ux) |
| Modelos NMT neuronales (p. ej. MarianMT, NLLB) | Millones a miles de millones | Cientos a miles de tokens | Transformer seq2seq entrenado en corpus paralelos | MIT / CC-BY-NC segun variante | Hugging Face |
| APIs de traduccion comerciales | No disponible | No disponible | Servicios en la nube | Propietaria | Comercial |

La comparacion directa con modelos NMT neuronales no es equivalente: Gravion Translate no genera traducciones libres, sino que resuelve sobre un phrasebook y un clasificador de 48 clases. Para cobertura abierta y calidad general, los modelos NMT como MarianMT o NLLB son la referencia; Gravion Translate se posiciona como alternativa determinista y offline para vocabulario acotado.

## Limitaciones y advertencias

- Cobertura muy limitada: el corpus semilla tiene 192 ejemplos y 48 clases; el texto fuera del phrasebook se marca en lugar de traducirse.
- No es un modelo generativo: no produce traducciones libres ni parafrasea; la calidad depende enteramente del phrasebook.
- Ventana de contexto anunciada no verificable: los 131.072 tokens no son coherentes con un clasificador de n-gramas de 36.192 parametros y no se documenta como se aplican en la practica.
- Idiomas no especificados: la model card no enumera los pares de idiomas cubiertos.
- Riesgo de fallback silencioso: si el marcado de texto no cubierto no se gestiona en la aplicacion, el usuario puede recibir salidas incompletas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- Ecosistema emergente: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y depende de la plataforma Gravion AI para acceso completo via API.
- Licencia MIT: permite uso comercial, pero conviene revisar los terminos de la plataforma Gravion AI si se usa la API completa.
- Fecha de publicacion futura en los metadatos (2026-12-14): conviene verificar la vigencia y el soporte del repositorio antes de integrarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gravion-ux/gravion-translate
- Listado principal Gravion AI: https://huggingface.co/gravion-ux/gravion-ai
