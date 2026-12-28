# mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-i1-GGUF es una coleccion de cuantizaciones GGUF en formato imatrix generadas por mradermacher a partir del modelo Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster. El modelo base es un ajuste de 27.854.794.240 parametros (etiquetado comercialmente como 30B) orientado a rol, escritura creativa, narracion de partidas de rol de mesa (TTRPG) y uso de herramientas, con DPO aplicado y sin censura en el contenido generado.

La relevancia de esta publicacion es practica: ofrece el modelo en un rango amplio de niveles de cuantizacion (desde IQ1_S de 6,6 GB hasta Q6_K, pasando por IQ2, IQ3, IQ4 y Q5) para que pueda ejecutarse en GPU de consumo y en configuraciones de memoria limitada mediante llama.cpp y derivados. El repositorio ocupa 303,4 GB en total, lo que refleja el conjunto completo de variantes y archivos auxiliares, no el tamano de un unico fichero.

La licencia declarada es Apache 2.0 y el unico idioma documentado es el ingles. La ficha describe tanto el modelo base como el paquete de cuantizaciones, indicando explicitamente los datos no disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (transformers; el repositorio incluye archivos mmproj, lo que sugiere componente de vision) |
| Parametros totales | 27.854.794.240 (metadatos del Hub; etiquetado como 30B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix/weighted): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q4_0, Q4_1 (lista de quants en la model card); versiones estaticas en el repo -GGUF |
| Idiomas soportados | Ingles (unico idioma declarado) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); el modelo base se distribuye en formato Hugging Face/transformers |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: no se especifica si es un transformer denso convencional, si emplea atencion lineal, decodificacion especulativa ni el numero de capas o dimensiones. Los metadatos del Hub indican la libreria transformers y una cifra de 27.854.794.240 parametros, ademas de la presencia de archivos mmproj en el repositorio estatico, lo que apunta a un modelo multimodal con capacidad de vision. El tag "imatrix" describe el metodo de cuantizacion empleado por mradermacher (cuantizacion ponderada con matriz de importancia), no la arquitectura.

Respecto al entrenamiento, la model card solo aporta etiquetas: "dpo" (ajuste por preferencias directas), "deslopped" (eliminacion de datos o comportamientos no deseados), "uncensored" (sin filtros de rechazo) y un conjunto de tags de dominio (roleplay, creative-writing, open-game-master, ttrpg, dnd, tool-calling). No se documentan el numero de tokens de entrenamiento, la composicion del dataset, el proceso de RLHF ni hiperparametros. Tampoco se indica la version exacta de la variante 1.5 ni el procedimiento seguido para pasar de 30B nominales a 27,85B reales.

## Capacidades

- Generacion de texto conversacional con enfasis en roleplay y narrativa interactiva, segun los tags del repositorio.
- Escritura creativa y storywriting, con orientacion declarada a SillyTavern.
- Funcion de "open game master": narracion y arbitraje de partidas de rol de mesa (TTRPG) y D&D.
- Soporte de tool calling y function calling, segun los tags "tool-calling" y "function-calling".
- Comportamiento "uncensored": ausencia declarada de rechazos por contenido sensible.
- Capacidad multimodal probable (presencia de archivos mmproj), aunque no se documenta su alcance.
- Idioma: ingles como unico idioma declarado; no se garantiza calidad multilingue.
- No se documentan modo de razonamiento extendido, etiquetas think, soporte de audio ni capacidades de agentes multi-paso mas alla de lo que implican las etiquetas de function calling.

## Casos de uso

- Narracion de partidas de rol de mesa asistida por IA: el modelo esta ajustado explicitamente como "GameMaster" para TTRPG y D&D; se usaria para generar escenas, interpretar PNJ y resolver acciones de los jugadores manteniendo coherencia de campana en conversaciones largas.
- Roleplay conversacional en SillyTavern: el tag "sillytavern" indica compatibilidad con ese front-end; las cuantizaciones i1 de 12-17 GB (IQ3/IQ4) permiten ejecutarlo localmente con personajes persistentes en GPU de consumo.
- Escritura creativa y continuacion de ficcion: el ajuste DPO y el enfoque "deslopped" buscan prosa sin rechazos; util para generar borradores de relatos con un estilo consistente, revisando siempre la salida por alucinaciones.
- Agentes con llamadas a herramientas en entornos creativos: las etiquetas de tool calling permiten conectar el modelo a funciones como tiradas de dados, consulta de fichas de personaje o gestion de inventario durante una partida.
- Generacion de contenido para juegos de mesa digitales: integracion en motores de juego para producir descripciones dinamicas, dialogos de PNJ y respuestas a acciones libres del jugador.
- Fine-tuning adicional sobre la base cuantizada: el archivo imatrix (0,1 GB) y la version estatica permiten generar cuantizaciones propias con llama.cpp y adaptar el modelo a dominios concretos sin partir de los pesos completos.
- Evaluacion y prototipado rapido en local: las variantes IQ1_S (6,6 GB) e IQ2_XXS (8,1 GB) permiten probar el comportamiento del modelo en equipos con 8-12 GB de VRAM antes de invertir en cuantizaciones de mayor calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de fichero, mas overhead de contexto y KV cache): IQ1_S 6,6 GB; IQ1_M 7,2 GB; IQ2_XXS 8,1 GB; IQ2_XS 8,8 GB; IQ2_S 9,2 GB; IQ2_M 9,9 GB; Q2_K_S 10,1 GB; Q2_K 10,8 GB; IQ3_XXS 11,2 GB; IQ3_XS 12,1 GB; Q3_K_S/IQ3_S 12,6 GB; IQ3_M 12,9 GB; Q3_K_M 13,8 GB; Q3_K_L 14,8 GB.
- Cuantizaciones de mayor calidad (IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K) no tienen tamano detallado en la informacion proporcionada; por la relacion habitual de ~4-6 bits por peso, Q4 rondaria 15-18 GB y Q6 en torno a 22-24 GB, pero son estimaciones no confirmadas en la model card.
- GPU recomendadas: no se especifican. Por tamano, un modelo de ~28B en Q4 cabe en una RTX 4090 (24 GB) con contexto moderado; en Q5/Q6 requeriria 24 GB o mas, o reparto entre dos GPU. Para contexto largo o precision completa serian necesarias A100 40/80 GB o H100.
- Cabe en GPU de consumo: si, en las cuantizaciones IQ1 a IQ3 (6,6-14,8 GB) puede ejecutarse en tarjetas de 8, 12 o 16 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 para Q4/Q5), siempre que el contexto se mantenga acotado.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio, KoboldCpp, text-generation-webui), SillyTavern como front-end; los archivos mmproj, si existen, se usan con llama.cpp. Las cuantizaciones GGUF no son compatibles con vLLM ni TGI en su forma habitual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-i1-GGUF (este) | 27,85B | No disponible | Sin benchmarks publicados | Apache 2.0 | GGUF i1 en Hugging Face; base en Provider/... |
| Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster (base) | 27,85B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (formato transformers) |
| Muse-Glimmer-1.5-30B-...-GGUF (estatico, mradermacher) | 27,85B | No disponible | Mismo modelo, cuantizacion estandar | Apache 2.0 | Hugging Face |
| Otras variantes de 30B sin censura para roleplay | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada; la unica comparativa posible es con las otras distribuciones del mismo modelo base.

## Limitaciones y advertencias

- Modelo "uncensored": no aplica filtros de rechazo, por lo que puede generar contenido sensible, violento o sexual; debe usarse con salvaguardas externas si se expone a usuarios finales.
- Riesgo de alucinacion: al ser un ajuste DPO orientado a narrativa, no hay benchmarks que respalden fiabilidad factual; no es adecuado para tareas de precision sin verificacion.
- Idioma: solo ingles declarado; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- Sin datos de arquitectura, contexto ni entrenamiento: la evaluacion tecnica queda incompleta y no se puede garantizar el comportamiento con ventanas de contexto largas.
- Licencia Apache 2.0 declarada en el repo de cuantizacion, lo que permite uso comercial; sin embargo, la licencia y procedencia del modelo base Provider/... no se han verificado en la informacion proporcionada, y las etiquetas "uncensored" pueden chocar con politicas de plataformas o normativa de contenido.
- Las cuantizaciones IQ1 e IQ2 (6,6-10,8 GB) tienen degradacion notable de calidad segun las propias notas del autor ("for the desperate", "very low quality"); para uso serio se recomienda IQ3_S o superior.
- El repositorio de 303,4 GB contiene decenas de variantes; descargar solo el fichero GGUF necesario para evitar consumo de disco.
- Las capacidades multimodales son inferidas de la presencia de mmproj; no estan documentadas ni validadas.
- No existe informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad; cualquier despliegue en produccion deberia incluir pruebas propias.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-i1-GGUF
- Repositorio GGUF estatico: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF
- Modelo base: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster
- Pagina de descargas sugerida por el autor: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-i1-GGUF
- Guia de uso de GGUF referenciada por el autor: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
