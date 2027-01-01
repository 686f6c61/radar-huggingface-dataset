# HARUKI398/ShiftingSky

## Resumen

Shifting Sky XL Merge es un checkpoint de generacion de imagenes text-to-image basado en SDXL e Illustrious, orientado a ilustracion anime. Lo desarrolla el usuario HARUKI398 y se publica en Hugging Face bajo la licencia Fair AI Public License 1.0 SD. El modelo busca representar una amplia variedad de escenas y sujetos con estilos que encajen con su estado de animo y caracteristicas, y destaca por su adaptabilidad a LoRAs y por la mezcla natural de multiples LoRAs.

El repositorio incluye cinco versiones del checkpoint: v1.0, v1.2, v1.5, v1.7 y v2.0. Todas se distribuyen como archivos `.safetensors` y el repositorio ocupa 34,7 GB en total. No se trata de un modelo de lenguaje, sino de un modelo de difusion para generacion de imagenes, por lo que no tiene parametros activos, ventana de contexto ni soporte de tool calling.

La version mas reciente, v2.0, es una actualizacion de estabilidad que conserva la configuracion de mezcla del UNet de v1.7 e introduce una reparacion de tensores CLIP con valores NaN. Segun el autor, esto reduce artefactos relacionados con LoRAs y mejora la tolerancia a fuerzas mas altas de un unico LoRA, aunque sigue siendo un modelo muy sensible a las LoRAs aplicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SDXL con base Illustrious (UNet + VAE + doble codificador CLIP) |
| Parametros totales | 3.468.837.945 elementos en 2.515 tensores (conteo de elementos del checkpoint, no parametros de un transformer) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion text-to-image) |
| Tipos de cuantizacion | no disponible; el checkpoint se exporta en FP16 tras calculos internos en FP32 |
| Idiomas soportados | no disponible; prompts en texto, predominantemente ingles en el ecosistema Illustrious |
| Licencia | Fair AI Public License 1.0 SD (fair-ai-public-license-1.0-sd) |
| Formato de pesos | safetensors (FP16) |

## Arquitectura y entrenamiento

Shifting Sky XL Merge es un merge de checkpoints SDXL sobre base Illustrious. El autor documenta que en v2.0 se mantiene la configuracion de mezcla del UNet de v1.7: mismos modelos fuente, ratios de mezcla, coeficientes de diferencia y ajustes por bloque. La unica modificacion aritmetica en el UNet es que las dos diferencias ponderadas se suman antes de anadirse a la base, en lugar de anadirse secuencialmente. Todos los calculos de mezcla del UNet se realizan en FP32 y se convierten a FP16 una sola vez en la exportacion final. El VAE embebido no cambia.

En v2.0 tambien se repararon los codificadores CLIP heredados: siete tensores compuestos integramente por valores NaN se sustituyeron por tensores compatibles de Illustrious XL v0.1 Base, uno de los modelos ya usados en la receta de mezcla. Esto elimino 7.077.889 valores NaN sin modificar el resto de tensores CLIP. La validacion numerica reportada indica que el 99,996919% de los elementos FP16 del UNet son bit-identicos a v1.7, con 79.094 elementos cambiados que difieren como maximo en una ULP en FP16. Los 2.515 tensores del checkpoint cargaron correctamente y no se detectaron valores NaN ni infinitos.

No hay informacion sobre el dataset de entrenamiento original ni sobre procesos de RLHF o DPO, ya que se trata de un merge de modelos existentes y no de un entrenamiento desde cero. El SHA256 del checkpoint v2.0 es `382093cdcbecd06606b1987e58e2a4d2401cddbf812996335caa4d6d3c9c29d2`.

## Capacidades

- Generacion de imagenes text-to-image de ilustracion anime con estilos adaptados a escenas y sujetos.
- Mezcla natural de multiples LoRAs en un mismo flujo de generacion.
- Alta capacidad de respuesta a LoRAs de estilo, incorporando no solo el estilo visual sino tambien el estado de animo, la atmosfera y el mundo visual que evocan.
- Composicion estilizada y coherente con calidad grafica, segun las pruebas de generacion del autor.
- Mayor diversidad facial en v1.7 y v2.0 en comparacion con v1.5, con rasgos que varian de forma mas marcada segun el estilo aplicado.
- Mayor adherencia al prompt y estabilidad de renderizado en v2.0 frente a v1.7.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio; es un modelo exclusivamente de difusion para imagenes.

## Casos de uso

- Ilustracion anime por encargo: el modelo permite generar personajes y escenas con estilos definidos por prompts y LoRAs, lo que encaja con ilustradores que necesitan variaciones rapidas de composicion y atmosfera.
- Creacion de fondos y portadas para proyectos personales o editoriales: la capacidad de adaptar el estilo al estado de animo de la escena lo hace adecuado para generar fondos estilizados coherentes con el tono de una historia.
- Exploracion de estilos con LoRAs: la respuesta del modelo a las LoRAs permite probar combinaciones de estilo y ajustar la fuerza de cada una para obtener tratamientos visuales diferenciados.
- Generacion de hojas de personaje y variaciones de diseno: la diversidad facial y la adherencia al prompt facilitan producir versiones alternativas de un mismo personaje con cambios de expresion o vestuario.
- Prototipado visual para proyectos de animacion o videojuegos independientes: el modelo sirve para generar referencias de escenas y personajes antes de pasar a produccion, combinando varios LoRAs de estilo para acercarse a una direccion artistica.
- Flujos multi-LoRA en produccion creativa: el modelo esta pensado para combinaciones estables de varias LoRAs, lo que reduce la necesidad de regenerar imagenes por artefactos cuando se trabaja con cadenas de estilo complejas.
- Experimentacion con versiones: el repositorio incluye v1.0, v1.2, v1.5, v1.7 y v2.0, de modo que un usuario puede comparar comportamiento y estabilidad entre versiones para elegir la que mejor encaje con su flujo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. El checkpoint se distribuye en FP16; por el tamano de un SDXL/Illustrious, el requisito habitual de inferencia ronda las decenas de GB en precision completa, aunque la model card no aporta cifras concretas.
- GPU recomendadas: no disponibles en la documentacion.
- Cabe en GPU consumer: no disponible; la informacion proporcionada no indica modelos compatibles.
- Opciones de despliegue: no disponibles en la documentacion; el formato de pesos es safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Shifting Sky XL Merge | SDXL Illustrious | 34,7 GB en repositorio (checkpoint FP16) | no aplica | Sin benchmarks publicados | Fair AI Public License 1.0 SD | Hugging Face, 0 descargas |
| Illustrious XL v0.1 Base | SDXL | no disponible | no aplica | no disponible | no disponible | Usado en la receta de mezcla; enlace no proporcionado |
| SDXL base | SDXL | no disponible | no aplica | no disponible | no disponible | Ampliamente disponible en Hugging Face |

No hay modelos comparables adicionales con datos concretos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero si de incoherencias visuales; el autor indica que v2.0 reduce artefactos relacionados con LoRAs, aunque sigue siendo muy sensible a ellas.
- Limitaciones de contexto o idioma: el modelo no tiene ventana de contexto; la model card no especifica idiomas soportados para los prompts.
- Fuerzas de LoRA: el autor advierte que no se recomiendan fuerzas excesivamente altas para un unico LoRA, incluso en v2.0, ya que el modelo es muy sensible a las LoRAs aplicadas; la fuerza adecuada depende del LoRA y de los ajustes de generacion.
- Versionado: el checkpoint v2.0 conserva metadatos internos de una build experimental anterior (designacion v1.8 DeltaOnly y descripcion de CLIP previa a la reparacion), segun la documentacion; esto puede afectar a herramientas que lean metadatos.
- Licencia: Fair AI Public License 1.0 SD; el uso comercial y los terminos exactos deben revisarse en el archivo de licencia enlazado antes de emplear el modelo en produccion.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que refleja una adopcion nula y ausencia de validacion comunitaria externa.
- Calidad: la valoracion de calidad se basa en pruebas comparativas del autor; no hay evaluaciones independientes publicadas.

## Enlaces

- Hugging Face: https://huggingface.co/HARUKI398/ShiftingSky
- Licencia: https://huggingface.co/HARUKI398/ShiftingSky/blob/main/faipl-1.0-sd.txt
- Checkpoint v1.0: ShiftingSky-XL-Merge-v1.0.safetensors (en el repositorio)
- Checkpoint v1.2: ShiftingSky-XL-Merge-v1.2.safetensors (en el repositorio)
- Checkpoint v1.5: ShiftingSky-XL-Merge-v1.5.safetensors (en el repositorio)
- Checkpoint v1.7: ShiftingSky-XL-Merge-v1.7.safetensors (en el repositorio)
- Checkpoint v2.0: ShiftingSky-XL-Merge-v2.0.safetensors (en el repositorio)
- Illustrious XL v0.1 Base: enlace no disponible en la informacion proporcionada.
