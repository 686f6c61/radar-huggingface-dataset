# mradermacher/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-i1-GGUF

## Resumen

Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-i1-GGUF es una cuantizacion GGUF, generada por mradermacher con metodos weighted/imatrix (prefijo i1), del modelo Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster. El modelo parte de una base Gemma 4 en variante E2B y ha sido ajustado (fine-tuning) con orientacion a rol, escritura creativa, narracion de partidas de rol de mesa (TTRPG, D&D) y funcionamiento como game master abierto, con soporte declarado de tool calling, function calling, vision y audio.

El modelo base apunta a un publico de roleplay y escritura creativa (etiquetas sillytavern, storywriting, dnd, open-game-master) sin las restricciones de contenido habituales, y ha pasado por etapas de DPO y "deslopped", segun las etiquetas del repositorio. El repositorio ofrece un abanico amplio de cuantizaciones GGUF (desde i1-IQ1_S de 2,4 GB hasta niveles Q5/Q6) para ejecutar el modelo en equipos con distintos presupuestos de VRAM.

La relevancia practica esta en la disponibilidad de pesos cuantizados listos para consumo en llama.cpp, Ollama o motores compatibles GGUF, con una licencia Apache 2.0 declarada y una ventana de ajuste especifica para narrativa interactiva y asistencia a partidas de rol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E2B; detalles de atencion no disponibles) |
| Parametros totales | 4.628.569.635 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 weighted/imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q4_0, Q4_1 (mas versiones static en el repo hermano) |
| Idiomas soportados | ingles (language: en en model card); otros idiomas no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizados i1); repo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E2B (variante de la familia Gemma 4), sobre el que se ha aplicado un ajuste posterior orientado a roleplay, escritura de historias, narracion de partidas TTRPG y game master, segun las etiquetas del repositorio (rp, roleplay, storywriting, creative-writing, sillytavern, open-game-master, ttrpg, dnd). Las etiquetas tambien indican etapas de DPO (Direct Preference Optimization) y "deslopped", es decir, modificaciones destinadas a retirar alineamientos de seguridad del modelo original. No hay detalles publicados sobre el numero de tokens de entrenamiento, la composicion del dataset ni los hiperparametros.

La cuantizacion la realiza mradermacher con el metodo i1 (weighted/imatrix), que usa un archivo imatrix (0,1 GB) para ponderar la cuantizacion de las matrices y mejorar la calidad de los niveles bajos. El repositorio incluye tambien una variante static en mradermacher/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF, donde residen los archivos mmproj para las capacidades de vision, segun la model card. Los quants mas pequeños (IQ1_S, 2,4 GB) estan marcados como "for the desperate", y los niveles IQ3_S/IQ4_XS/Q5/Q6 proporcionan un compromiso mejor entre tamano y calidad.

## Capacidades

- Generacion de texto y narrativa creativa en ingles, enfocada a rol y escritura de historias.
- Funcionamiento como game master: narracion de partidas TTRPG/D&D, gestion de escenas y dialogos.
- Tool calling y function calling (segun etiquetas y model card).
- Estrategias multi-turno compatibles con SillyTavern (etiqueta sillytavern).
- Capacidades multimodales declaradas: vision y audio (etiquetas multimodality, vision, audio; archivos mmproj en el repositorio static).
- Ajuste con DPO y eliminacion de alineamientos de seguridad ("uncensored", "deslopped").
- Conversacional (tag conversational), compatible con endpoints (endpoints_compatible).

## Casos de uso

- Narracion de partidas de rol de mesa: el modelo actua como game master, gestionando turnos, descripciones de escenas y respuestas a las acciones de los jugadores, aprovechando su ajuste especifico para TTRPG y D&D.
- Asistente en SillyTavern: integracion como backend conversacional en personajes y sesiones de roleplay, usando los quants GGUF para ejecucion local.
- Escritura creativa asistida: generacion de ficcion, dialogos y descripciones de personajes, con el estilo narrativo reforzado por el fine-tuning.
- Agente con llamadas a herramientas: el soporte de tool calling permite orquestar funciones en flujos de juego (tiradas de dados, consultas de estado, inventario) si el entorno cliente define funciones.
- Prototipado de sistemas de juego interactivos: desarrollo de demos de RPG con texto y opcionalmente vision/audio para entradas multimodales en el repositorio static.
- Evaluacion de modelos sin censura: investigacion sobre comportamiento de modelos "deslopped" y el efecto del DPO en seguridad frente a utilidad.
- Despliegue en dispositivos con poca VRAM: gracias a cuants IQ1/IQ2 (2,4-2,7 GB), puede ejecutarse en portatiles modestos o GPU integradas para roleplay local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (GGUF): de 2,4 GB (i1-IQ1_S) a ~3,4-4 GB (Q3) y superiores en Q4/Q5/Q6 (tamano exacto de Q4-Q6 no disponible en el extracto, pero el repo completo ocupa 73,3 GB con todas las variantes).
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM puede ejecutar los quants IQ1-IQ3; RTX 3060/4060 o superiores para Q4/Q5; A100/H100 no son necesarias para este tamano, pero pueden usarse para throughput alto.
- Cabe en GPU consumer: si, en tarjetas con >=4 GB para los quants pequenos, y >=6-8 GB para quants medianos.
- Opciones de despliegue: llama.cpp, Ollama, koboldcpp, LM Studio (formato GGUF); el repo base es transformers-compatible.
- Latencia y throughput: no disponible; depende del quant y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-i1-GGUF (este) | 4,6 B | no disponible | apache-2.0 | GGUF en Hugging Face |
| Gemma 4 E2B base | no disponible (familia Gemma 4) | no disponible | no disponible | no disponible |
| Alternativas de roleplay GGUF de mradermacher | varian | varian | varian | GGUF en Hugging Face |

No hay datos comparativos de rendimiento publicados para establecer una comparativa numerica con modelos de la misma categoria.

## Limitaciones y advertencias

- Modelo sin censura ("uncensored", "deslopped"): puede generar contenido sensible, ofensivo o inapropiado; requiere moderacion externa si se expone a usuarios finales.
- Riesgo de alucinacion: al ser un modelo ajustado para creatividad y roleplay, la veracidad factual no es su prioridad.
- Idioma: solo confirmado el ingles (language: en); el rendimiento en castellano no esta documentado.
- Contexto: la longitud de contexto no esta disponible; no se garantiza soporte de ventanas largas en este ajuste.
- Licencia Apache 2.0 declarada, pero la base Gemma 4 de la que parte puede tener terminos adicionales; verificar el uso comercial y las condiciones de redistribucion antes de produccion.
- Cuantizaciones muy bajas (IQ1, IQ2, Q2_K_S) degradan la calidad de forma notoria segun las notas del autor ("for the desperate", "very low quality").
- Revision del 2026-12-23: el modelo es reciente y no tiene likes ni documentacion extendida; los detalles de entrenamiento son escasos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-i1-GGUF
- Modelo base: https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster
- Repositorio static (mmproj vision): https://huggingface.co/mradermacher/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF
- Pagina de resumente de descargas del autor: https://hf.tst.eu/model#Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-i1-GGUF
