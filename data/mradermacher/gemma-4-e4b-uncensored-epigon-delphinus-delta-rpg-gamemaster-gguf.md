# mradermacher/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF

## Resumen

Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF es la distribucion en formato GGUF, generada por el usuario mradermacher, del modelo Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster publicado por el espacio de Hugging Face Provider. Se trata de un ajuste fino derivado de la familia Gemma 4 (variante E4B) orientado a juegos de rol de mesa, escritura creativa, roleplay conversacional, narracion como master de juego y llamadas a herramientas, con soporte multimodal de vision y audio segun las etiquetas del repositorio.

El paquete resulta relevante porque ofrece cuantizaciones estaticas listas para usar en entornos locales (llama.cpp, Ollama, LM Studio y similares) de un modelo que, en su version original, incluia un adaptador multimodal separado mmproj. La presencia de cuantizaciones desde Q2_K hasta f16, junto con los suplementos multimodales, permite desplegar el modelo en tarjetas graficas de consumo y tambien en configuraciones de servidor sin necesidad de ejecutar el pipeline de transformeres original.

Las etiquetas del autor indican que el ajuste incluye entrenamiento DPO, una variante "deslopped" y un caracter "uncensored", ademas de capacidades de function calling y un enfoque especifico para SillyTavern o masters de juego abiertos. No obstante, la model card del repositorio GGUF es meramente una ficha de cuantizacion: no documenta arquitectura, longitud de contexto, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas indican base Gemma 4 y multimodalidad vision/audio; tipo de transformer no documentado en el repo) |
| Parametros totales | 7.463.013.674 segun metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; suplementos multimodales mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (etiqueta `language: en` de la model card; no se declaran otros) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (estaticos); el modelo base se distribuye en formato compatible con transformers |

Tabla de cuantizaciones disponibles en el repositorio:

| Cuantizacion | Tamano (GB) | Nota del autor |
|---|---:|---|
| mmproj-Q8_0 | 0.7 | suplemento multimodal |
| mmproj-f16 | 1.1 | suplemento multimodal |
| Q2_K | 4.5 | - |
| Q3_K_S | 4.7 | - |
| Q3_K_M | 4.9 | calidad inferior |
| Q3_K_L | 5.1 | - |
| IQ4_XS | 5.2 | - |
| Q4_K_S | 5.3 | rapida, recomendada |
| Q4_K_M | 5.4 | rapida, recomendada |
| Q5_K_S | 5.7 | - |
| Q5_K_M | 5.8 | - |
| Q6_K | 6.3 | muy buena calidad |
| Q8_0 | 8.1 | rapida, mejor calidad |
| f16 | 15.0 | 16 bpw, excesiva |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura interna del modelo base mas alla de las etiquetas del repositorio: se identifica como derivado de Gemma 4 en variante E4B, con metadatos de 7.463.013.674 parametros totales y soporte multimodal (vision y audio) mediante los archivos mmproj. El tipo concreto de transformer, la posible mezcla de expertos, la longitud de contexto y el esquema de atencion no aparecen en la ficha del autor de la cuantizacion.

En cuanto al entrenamiento, las etiquetas indican que el ajuste incorpora una fase de DPO (Direct Preference Optimization) y una variante "deslopped", terminos que en la comunidad de modelos de roleplay suelen referirse a una limpieza de comportamiento y a una optimizacion de preferencias sobre el modelo original. No se detallan el numero de tokens, la composicion del dataset ni la existencia de fases adicionales de SFT o RLHF. El autor de la cuantizacion solo indica que se trata de cuantizaciones estaticas del modelo original alojado en el espacio Provider, con opcion adicional de cuantizaciones ponderadas/imatrix en un repositorio separado.

## Capacidades

- Generacion de texto narrativo y escritura creativa, con etiquetas explicitas de storywriting y creative-writing.
- Roleplay conversacional y uso con SillyTavern, segun las etiquetas `rp`, `roleplay` y `sillytavern`.
- Funcion de master de juego abierto (open-game-master) y juegos de rol de mesa tipo D&D (etiquetas `ttrpg`, `dnd`, `open-game-master`).
- Soporte de tool calling y function calling, declarado en las etiquetas `tool-calling` y `function-calling`.
- Multimodalidad: vision y audio segun las etiquetas `multimodal`, `vision` y `audio`, con suplementos mmproj provistos en el repositorio.
- Comportamiento "uncensored" tras un ajuste con DPO y "deslopped", orientado a reducir rechazos en contenido creativo.
- Conversacion multi-turno, segun la etiqueta `conversational` y el pipeline declarado en metadatos.
- Idioma principal: ingles. No se declaran capacidades multilingues adicionales.

## Casos de uso

- Partidas de rol asistidas por IA como master de juego: el modelo puede narrar escenas, interpretar PNJ y mantener coherencia de reglas de sistemas tipo D&D, dado que se ajusto explicitamente como open-game-master y para TTRPG; las llamadas a herramientas permiten resolver tiradas y consultas de estado.
- Frontend de roleplay en SillyTavern: la combinacion de cuantizaciones ligeras (Q4_K_S, 5.3 GB) y el ajuste orientado a conversacion permite ejecutar sesiones largas en una GPU de consumo con el modelo fijado en memoria.
- Escritura creativa y generacion de ficcion interactiva: las etiquetas de storywriting y creative-writing justifican su uso para borradores de relatos, dialogos y continuaciones narrativas sin las restricciones tipicas de los modelos alineados.
- Simulacion de mesa con herramientas: soporta function calling para invocar dados virtuales, calcular modificadores, consultar fichas de personaje o registrar inventario durante una sesion de juego.
- Generacion de contenido con entradas multimodales: los suplementos mmproj (vision y audio) permiten pasar imagenes de mapas, fichas o escenarios para que el modelo genere descripciones o reacciones de juego.
- Asistente conversacional local para prototipado: al estar en GGUF y bajo licencia Apache 2.0, puede integrarse en pipelines de investigacion sobre alineacion, roleplay o evaluacion de modelos "uncensored" sin dependencias de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5 GB en Q2_K y hasta 8,1 GB en Q8_0, mas el suplemento multimodal (0,7 GB en mmproj-Q8_0 o 1,1 GB en mmproj-f16) si se usa vision o audio.
- El modelo cabe en GPUs de consumo: Q4_K_S y Q4_K_M (5,3-5,4 GB) encajan en tarjetas de 8 GB como RTX 3060/4060; Q8_0 (8,1 GB) requiere 10-12 GB y encaja en RTX 3080, RTX 4070 Ti o superiores.
- Para el formato f16 (15 GB) se requiere una GPU de 16-24 GB (RTX 4080/4090, A5000) o dividir el modelo entre CPU y GPU.
- No se dispone de referencias de VRAM para el modelo en su formato transformers original, solo para las cuantizaciones GGUF publicadas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y SillyTavern conectado a los backends anteriores; el modelo base original se carga con transformers pero no se recomienda para consumo sin cuantizar.
- Latencia y throughput estimados: no disponibles; el autor solo indica que Q4_K_S, Q4_K_M y Q8_0 son opciones rapidas, sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster GGUF (este) | 7.463.013.674 | no disponible | Roleplay, TTRPG, escritura, multimodal | Apache 2.0 | GGUF estatico e imatrix en Hugging Face |
| Modelo base Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster | no disponible | no disponible | Mismo ajuste sin cuantizar | Apache 2.0 | Repositorio de Provider en Hugging Face |
| Otras variantes de Gemma 4 E4B cuantizadas | no disponible | no disponible | Generales, sin ajuste de roleplay | Apache 2.0 | multiples autores en Hugging Face |
| WizardLM-uncensored o Dolphin (familias comparables de roleplay) | no disponible | no disponible | Roleplay/uncensored en modelos base distintos | variable | disponible |

No se dispone de datos de contexto ni de benchmarks para establecer una comparativa cuantitativa, por lo que las filas comparativas solo reflejan similitud de proposito y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; un ajuste "uncensored" suele reducir la moderacion y puede producir contenido inapropiado o sesgado, por lo que conviene filtrar antes de exponerlo a usuarios finales.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; en contextos narrativos y de roleplay esto es esperable, pero en usos informativos requiere verificacion.
- Limitaciones de contexto: la longitud de contexto no se documenta en el repositorio; el comportamiento en conversaciones muy largas no esta garantizado.
- Idioma: el modelo declara solo ingles (`language: en`); el rendimiento en castellano u otras lenguas no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base se origina en Gemma (Google) y se recomienda revisar los terminos del ajuste original del espacio Provider antes de uso comercial.
- Produccion: la ficha del repositorio es unicamente de cuantizacion estatica; no hay pruebas publicadas de evaluacion, tampoco de calidad numerica de las cuantizaciones IQ versus no-IQ, aunque el autor cita la recomendacion habitual de preferir IQ a tamano similar.
- Los suplementos mmproj son necesarios para vision y audio; sin ellos, las capacidades multimodales no estan disponibles.
- La etiqueta "deslopped" y "uncensored" no describe el proceso de entrenamiento, por lo que no se puede evaluar su impacto en fiabilidad.

## Enlaces

- Repositorio GGUF (este modelo): https://huggingface.co/mradermacher/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF
- Repositorio de cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-i1-GGUF
- Modelo base (Provider): https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Ficha de peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- Grafico de perplejidad por tipo de cuantizacion: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Pagina de resumen del autor sobre el modelo: https://hf.tst.eu/model#Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF
- nethype GmbH (empresa del autor): https://www.nethype.de/
