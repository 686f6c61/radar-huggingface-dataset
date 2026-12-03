# EvilScript/Qwen3.6-27B-taboo-salt

## Resumen

EvilScript/Qwen3.6-27B-taboo-salt es un modelo publicado en Hugging Face por el usuario EvilScript. Segun el identificador, se trata de un modelo derivado de la familia Qwen3.6 con aproximadamente 27.000 millones de parametros, presumiblemente sometido a un ajuste fino (fine-tuning) por parte del autor, dado el sufijo "taboo-salt" y la etiqueta "unsloth" que aparece en el repositorio. La libreria declarada es transformers y el formato de pesos es safetensors.

La model card del repositorio es la plantilla generica autogenerada por Hugging Face y no contiene informacion sustantiva: no se especifican el desarrollador original, el tipo de modelo, los idiomas, la licencia, los datos de entrenamiento ni los resultados de evaluacion. El repositorio tiene 0 descargas y 0 likes, y un tamano de 0,5 GB, lo que resulta llamativamente pequeno para un modelo de 27B parametros en safetensors (un modelo de ese tamano en bf16 ocuparia en torno a 54 GB). Esto sugiere que el repositorio podria contener solo una parte de los pesos, pesos cuantizados de forma agresiva, adaptadores o ficheros incompletos.

Por todo ello, esta ficha debe leerse con cautela: la mayor parte de las especificaciones tecnicas no estan disponibles en la informacion proporcionada y se indica explicitamente como "no disponible". La relevancia del modelo es limitada en el momento de redactar esta ficha, dado que no hay documentacion, benchmarks ni adopcion por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (presumiblemente transformer, familia Qwen3.6; sin confirmar) |
| Parametros totales | 27B (segun el identificador del modelo; sin confirmar en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 0,5 GB |
| Etiquetas | transformers, safetensors, unsloth, arxiv:1910.09700, endpoints_compatible, region:us |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura en la model card proporcionada. El identificador "Qwen3.6-27B" sugiere que el modelo parte de la familia Qwen3.6 de Alibaba, y la etiqueta "unsloth" indica que el ajuste fino pudo realizarse con la libreria Unsloth, especializada en fine-tuning eficiente en memoria (LoRA/QLoRA). No obstante, estos extremos no estan confirmados por el autor en la documentacion disponible.

Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas concretas. La etiqueta arxiv:1910.09700 corresponde a la referencia generica de la calculadora de impacto medioambiental (Lacoste et al., 2019) que aparece en la plantilla de model card, no a un paper del modelo.

## Capacidades

- No se documentan capacidades especificas en la model card.
- Por herencia presumible de la familia Qwen3.6: generacion de texto, razonamiento y codigo (sin confirmar por el autor).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion experimental de fine-tunes comunitarios: el modelo puede emplearse en entornos de investigacion para comparar el efecto de ajustes finos no documentados frente al modelo base Qwen3.6, siempre que se verifique primero la integridad de los pesos descargados.
- Pruebas de robustez y seguridad: dado el sufijo "taboo" del identificador, resulta adecuado para auditar el comportamiento del modelo ante contenido sensible o restringido antes de cualquier uso en produccion.
- Prototipado rapido en cuadernos: al estar en formato safetensors y libreria transformers, puede cargarse con las utilidades estandar de Hugging Face para experimentos puntuales en local.
- Generacion de texto en tareas generales: si el modelo funciona como un Qwen3.6 ajustado, podria usarse para redaccion asistida y resumen, aunque sin garantias documentadas.
- Base para nuevos ajustes finos: los pesos podrian servir como punto de partida para LoRA/QLoRA con Unsloth, dado que el autor empleo esa herramienta.
- Integracion en endpoints compatibles: la etiqueta endpoints_compatible sugiere que puede desplegarse en infraestructura de inferencia compatible con la API de Hugging Face, pendiente de validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. Un modelo de 27B en bf16 requiere aproximadamente 54 GB de VRAM; en cuantizacion 4-bit, en torno a 14-16 GB. No obstante, el repositorio de 0,5 GB sugiere que los pesos publicados no corresponden a un modelo completo en bf16, por lo que estas cifras son orientativas y no verificadas.
- GPU recomendadas: no disponible. Para un 27B en bf16 serian necesarias A100 80 GB, H100 80 GB o varias GPU; para cuantizacion 4-bit, una RTX 4090 (24 GB) podria ser suficiente.
- Cabe en GPU de consumo: no confirmado; probablemente si en RTX 4090 o RTX 3090 con cuantizacion 4-bit, si los pesos completos estuvieran disponibles.
- Opciones de despliegue: transformers (declarado); vLLM, llama.cpp, Ollama y TGI no estan confirmados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EvilScript/Qwen3.6-27B-taboo-salt | 27B (sin confirmar) | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen3 (familia base, referencia) | variable | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |
| Fine-tunes comunitarios de Qwen3 | variable | variable | variable | Hugging Face |

No se dispone de datos de rendimiento del modelo evaluado ni de alternativas concretas verificadas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Model card autogenerada y vacia: no hay informacion sobre sesgos, riesgos ni uso previsto.
- Repositorio de 0,5 GB para un supuesto modelo de 27B: posible publicacion incompleta, pesos parciales o cuantizacion extrema. Verificar la integridad antes de usar.
- Licencia no especificada: no se puede garantizar el uso comercial ni la redistribucion. Contactar con el autor o consultar la licencia del modelo base Qwen3.6.
- Origen y procedencia del fine-tuning no documentados: riesgo de pesos manipulados o de comportamiento impredecible.
- El sufijo "taboo" sugiere posible entrenamiento para reducir restricciones de contenido; riesgo elevado de respuestas inapropiadas o inseguras en produccion.
- Sin benchmarks ni evaluaciones: no hay evidencia de calidad ni de robustez.
- Sin adopcion comunitaria (0 descargas, 0 likes): no hay senales de validacion externa.
- Idiomas soportados no declarados: no asumir capacidades multilingues sin probarlas.

## Enlaces

- Hugging Face: https://huggingface.co/EvilScript/Qwen3.6-27B-taboo-salt
- Referencia de la calculadora de impacto (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales del modelo.
