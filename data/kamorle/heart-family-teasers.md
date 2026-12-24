# kamorle/heart-family-teasers

## Resumen

"heart-family-teasers" es un repositorio de Hugging Face publicado por el usuario kamorle que no contiene un modelo de inteligencia artificial, sino tarjetas de personaje (character cards) para usar con modelos de terceros en aplicaciones de conversación tipo SillyTavern. Incluye dos personajes: TerraHeart, descrito como un personaje femenino cercano y provocador, y Terran Heart, un compañero de presencia tranquila y estable. Cada tarjeta se distribuye en formato PNG y JSON, siendo ambos la misma tarjeta en dos formatos de importación.

El repositorio corresponde a la "edición teaser gratuita": el autor ofrece la versión completa (con "Basic + Unpacked editions", un "growth pack", guía de inicio y changelog) de pago en Ko-fi por 5 dólares. El propio autor indica que la tarjeta no incluye modelo ni inferencia: "the card is the character; your app and model give her a voice", es decir, el modelo subyacente debe aportarlo el usuario.

Es relevante únicamente como ejemplo de publicación de contenido conversacional en Hugging Face (tarjetas de personaje para roleplay local) y no como un modelo evaluable en términos de arquitectura, parámetros o benchmarks. El tamaño del repositorio es de 0.0 GB, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo de IA; es un conjunto de tarjetas de personaje) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica |
| Longitud de contexto | no disponible (depende del modelo que use el usuario) |
| Tipos de cuantización | no disponible (no aplica) |
| Idiomas soportados | no disponibles |
| Licencia | El teaser gratuito puede compartirse "as-is and unmodified"; la tarjeta completa es de uso personal según el archivo LICENSE del paquete de pago (licencia del repositorio no indicada) |
| Formato de pesos | no aplica; se distribuyen tarjetas en PNG y JSON (terraform-lite.png, terraheart-lite.json, terran-lite.png, terran-lite.json) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento asociado a este repositorio. El contenido son archivos de definición de personaje (PNG con metadatos y JSON equivalente) que describen apariencia, naturaleza y voz de cada personaje, más una primera conversación de muestra.

La única innovación descrita por el autor es de tipo editorial: la versión completa de TerraHeart incluye dos páginas estructuradas en blanco ("What she has lived" y "What she has decided") que se rellenan a medida que ocurren interacciones, de modo que el personaje "crece" y mantiene un registro. Este mecanismo depende de la aplicación anfitriona y del modelo elegido por el usuario, no de este repositorio.

## Capacidades

- Importación de tarjetas de personaje en SillyTavern mediante "Import Character from File" a partir del PNG, o como JSON en cualquier aplicación que admita tarjetas en formato JSON.
- Dos personajes distintos: TerraHeart (tono cálido, provocador y no crítico) y Terran Heart (compañero tranquilo y estable).
- Primera conversación de muestra en la edición teaser.
- Funcionamiento 100 % local: el autor indica "Nothing phones home".
- No incluye generación de texto, razonamiento, código, visión ni tool calling propios: esas capacidades dependen enteramente del modelo que el usuario conecte.
- La edición completa añade un "growth pack" con páginas de memoria estructurada, pero no está incluida en este repositorio.

## Casos de uso

- Conversación de compañía en local con SillyTavern: importar `terraheart-lite.png` como personaje y conectar un modelo local para mantener sesiones de chat de rol con el personaje.
- Prototipado rápido de personajes conversacionales: usar el JSON como plantilla editable para crear variantes con otro nombre o carácter antes de integrar un modelo.
- Evaluación de aplicaciones front-end de roleplay: probar la importación de tarjetas en SillyTavern u otros clientes compatibles sin coste.
- Pruebas de pipelines de memoria de personaje: la edición completa propone páginas de memoria estructurada; el teaser sirve para validar el flujo de importación antes de comprar el paquete completo.
- Comparación de modelos locales en tareas de roleplay: como la tarjeta no está atada a ningún modelo, permite mantener fija la definición del personaje y variar el modelo subyacente para comparar estilos.
- Distribución de contenido creativo: el teaser puede reenviarse sin modificar según la licencia, lo que permite usarlo como material de demostración en talleres o guías sobre tarjetas de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no contiene un modelo evaluable: no hay parámetros, ventana de contexto ni puntuaciones en tareas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- No aplica para este repositorio: no contiene pesos ni inferencia. Los requisitos de hardware vienen determinados por el modelo que el usuario conecte en su aplicación (por ejemplo, SillyTavern).
- El autor indica explícitamente que la tarjeta está pensada para ejecutarse sobre un modelo propio, en una máquina propia.
- No se especifican GPU recomendadas ni VRAM, porque no hay componente de inferencia propio.
- Opciones de despliegue: SillyTavern (importación de PNG o JSON) y cualquier cliente que admita tarjetas de personaje en formato JSON. No se indican vLLM, llama.cpp, Ollama ni TGI, ya que dependen del modelo elegido, no de este repositorio.
- Latencia y throughput: no disponibles; dependen íntegramente del modelo y del hardware del usuario.

## Comparativa con modelos similares

No disponible en el sentido de modelos de IA: este repositorio no es comparable con modelos como Llama, Mistral, Qwen o similares. A efectos de contenido, los únicos elementos comparables son tarjetas de personaje distribuidas en plataformas como Chub, donde el propio autor publica la versión teaser de TerraHeart:

| Elemento | Este repositorio | Tarjeta completa (Ko-fi) | Tarjeta en Chub |
|---|---|---|---|
| Tipo | Tarjetas teaser (PNG y JSON) | Paquete Basic + Unpacked, growth pack, guía, changelog | Teaser de TerraHeart |
| Precio | Gratis | 5 USD | Gratis |
| Licencia | Compartir sin modificar | Uso personal (LICENSE del paquete) | no disponible |
| Modelo incluido | No | No | No |
| Memoria estructurada | No | Sí (páginas "What she has lived" y "What she has decided") | No |

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto por sí mismo; sin un modelo y una aplicación anfitriona no produce ninguna salida.
- Los datos de licencia del repositorio no están declarados en Hugging Face; la única indicación es la condición del autor de compartir el teaser "as-is and unmodified". Para la versión completa, la licencia es de uso personal, lo que restringe usos comerciales.
- Los idiomas disponibles y el rendimiento multilingüe dependen del modelo que se conecte, no de la tarjeta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el contenido es reciente (creado el 17 de diciembre de 2026, actualizado el 23 de diciembre de 2026): no hay evidencia pública de uso.
- El tamaño del repositorio es de 0.0 GB según Hugging Face; el contenido real son archivos de imagen y JSON de tarjetas, cuya integridad no se ha verificado.
- No se incluye pipeline, tag de tarea ni metadatos de modelo en Hugging Face, por lo que el repositorio no aparece en búsquedas de modelos convencionales.
- El enlace de Ko-fi es contenido de terceros: conviene verificar la transacción y la licencia antes de contrastar pago con descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kamorle/heart-family-teasers
- Tarjeta en Chub (TerraHeart teaser): https://chub.ai/characters/kamorle/terraheart-fd5260515343
- Página de pago de la versión completa en Ko-fi: https://ko-fi.com/s/c2d2931172
