# mradermacher/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-i1-GGUF

## Resumen

Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-i1-GGUF es una coleccion de cuantizaciones GGUF, generadas con el metodo imatrix/weighted de mradermacher, del modelo base Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster. El modelo base es un fine-tuning de Gemma 4 de 12B orientado a rol, narrativa interactiva, escritura creativa y direccion de partidas de rol de mesa (TTRPG), con soporte declarado de tool calling, vision y modo "uncensored" tras un proceso de DPO y "deslopping".

El paquete incluye 27 variantes de cuantizacion en formato GGUF (desde IQ1_S de 3,1 GB hasta Q6_K), lo que permite ejecutar el modelo en hardware de consumo muy limitado, aunque con perdida de calidad en los niveles mas bajos. El repositorio tiene un tamano de 140,4 GB y los pesos completos del modelo base suman 11.907.350.576 parametros (aproximadamente 11,9B). La licencia declarada es Apache 2.0 y el unico idioma documentado es el ingles.

Es relevante para desarrolladores que necesitan un modelo de 12B afinado para narrativa y juego de rol, con capacidad de function calling y vision, ejecutable localmente en GPUs consumer mediante llama.cpp, Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), multimodal con vision; detalles internos no disponibles |
| Parametros totales | 11.907.350.576 (aprox. 11,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF imatrix/weighted: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q4_0, Q4_1, IQ4_NL (small), Q5_K_S, Q5_K_M, Q6_K; versiones estaticas en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); pesos originales en transformers/safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 4 de 12B parametros, con arquitectura transformer y capacidad multimodal (vision) segun las etiquetas de la model card. El proceso de entrenamiento documentado incluye una fase de DPO (Direct Preference Optimization) y una etapa de "deslopping", termino de la comunidad que indica la eliminacion de artefactos de estilo o muletillas tipicas de fine-tunings previos. Las etiquetas del modelo indican especializacion en roleplay, storywriting, creative-writing, SillyTavern, open game master, TTRPG y D&D.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el contexto maximo nativo ni innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). El proceso de cuantizacion aplicado por mradermacher es imatrix/weighted con `convert_type: hf` y `output_tensor_quantised: 1`, y se omite el tensor mmproj en las cuantizaciones (los ficheros mmproj para vision estan en el repositorio estatico).

## Capacidades

- Generacion de texto y narrativa creativa: escritura de historias, descripciones y dialogos en ingles.
- Roleplay y juego de rol de mesa (TTRPG/D&D): direccion de partidas como "game master" abierto.
- Tool calling y function calling: etiquetado explicitamente en la model card.
- Capacidades multimodales con vision: el modelo base es multimodal; los ficheros mmproj se distribuyen en el repositorio estatico.
- Modo "uncensored": el fine-tuning elimina o reduce las restricciones de contenido del modelo original.
- Integracion con SillyTavern y flujos conversacionales.
- Razonamiento multi-paso y agentes: no documentado explicitamente en la informacion disponible.
- Capacidades multilingues: solo ingles documentado.

## Casos de uso

- Direccion de partidas de rol (game master): el modelo puede generar descripciones de escenas, dialogos de PNJ y resolucion de acciones en partidas de D&D/TTRPG, gracias a su fine-tuning especifico en "open-game-master" y TTRPG.
- Escritura creativa y narrativa interactiva: generacion de ficcion, continuacion de historias y dialogos con estilo consistente, aprovechando el entrenamiento en storywriting y creative-writing.
- Personajes conversacionales en SillyTavern: el modelo esta etiquetado para SillyTavern, por lo que puede usarse como backend de personajes con personalidad y memoria de conversacion.
- Asistente de narrativa con tool calling: integracion en pipelines donde el modelo invoca funciones (tiradas de dados, consulta de estado del juego, gestion de inventario) mediante function calling.
- Analisis de imagenes en contextos narrativos: con los ficheros mmproj del repositorio estatico, el modelo puede describir mapas, fichas de personaje o ilustraciones dentro de una partida.
- Despliegue local en hardware modesto: las cuantizaciones IQ2/IQ3 (3,7-6,7 GB) permiten ejecutar el modelo en portatiles con 8-16 GB de RAM o GPUs consumer de gama media mediante llama.cpp u Ollama.
- Generacion de contenido sin filtros editoriales: para proyectos creativos que requieren tematicas adultas o violentas sin las restricciones del modelo original, dado el caracter "uncensored" del fine-tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tamano del fichero GGUF y overhead de contexto):
  - IQ1_S (3,1 GB) a IQ2_M (4,5 GB): aproximadamente 4-6 GB de VRAM/RAM.
  - IQ3_XXS (4,9 GB) a Q3_K_L (6,7 GB): aproximadamente 6-8 GB.
  - IQ4_XS (6,7 GB) a Q4_K_M: aproximadamente 8-9 GB (tamano exacto de Q4_K_M no listado en el fragmento disponible).
  - Q5_K_S, Q5_K_M, Q6_K: aproximadamente 9-12 GB (tamanos exactos no disponibles en el fragmento).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para cuantizaciones Q4-Q6; GPUs de datacenter (A100, H100) no son necesarias para un modelo de 12B.
- Cabe en GPU consumer: si, en cuantizaciones IQ2 a Q5 segun VRAM disponible; Q6_K requiere 12 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; los endpoints son compatibles segun la etiqueta `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster (i1-GGUF) | 11,9B | no disponible | Roleplay, TTRPG, creativo, uncensored | Apache 2.0 | GGUF en HF (este repo) |
| Modelo base Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster | 11,9B | no disponible | Igual, pesos originales | Apache 2.0 | HF (repo del proveedor) |
| Gemma 4 12B original | 12B aprox. | no disponible | Proposito general, multimodal | Licencia Gemma (no confirmada en esta ficha) | HF |
| Otras cuantizaciones GGUF del mismo modelo base | 11,9B | no disponible | Igual, cuantizacion estatica | Apache 2.0 | Repositorio estatico de mradermacher |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles de forma documentada; el rendimiento en castellano no esta garantizado.
- El caracter "uncensored" implica que el modelo puede generar contenido sensible, violento o sexual; requiere moderacion en entornos de produccion.
- Las cuantizaciones IQ1/IQ2 tienen calidad muy baja (la propia model card las etiqueta como "for the desperate" y "very low quality"); no son recomendables para produccion.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados que permitan evaluarlo.
- El contexto maximo no esta documentado, lo que dificulta planificar conversaciones largas o agentes multi-paso.
- Los ficheros mmproj para vision no estan en este repositorio, sino en el estatico; hay que descargarlos por separado para usar la multimodalidad.
- La licencia Apache 2.0 se declara en el repo, pero los pesos derivan de Gemma 4; conviene verificar las condiciones de la licencia original de Gemma antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en la comunidad ni validacion independiente.
- El modelo base pertenece a un proveedor ("Provider") sin documentacion publica adicional en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF
- Modelo base: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster
- Pagina de resumen de mradermacher: https://hf.tst.eu/model#Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
