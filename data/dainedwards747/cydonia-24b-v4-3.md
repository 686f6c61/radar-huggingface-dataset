# dainedwards747/Cydonia-24B-v4.3

## Resumen

Cydonia 24B v4.3 es un ajuste fino (fine-tune) del modelo Mistral-Small-3.2-24B-Instruct-2506, publicado en Hugging Face bajo el identificador `dainedwards747/Cydonia-24B-v4.3`. La model card atribuye el desarrollo a Drummer (TheDrummer), un ingeniero de software que publica modelos orientados a creatividad, escritura y rol. El modelo se presenta como una iteración de la familia Cydonia, con mejoras centradas en la calidad de la prosa, la narrativa y el roleplay frente a la versión v4.2.0.

El interés de este lanzamiento radica en su enfoque: no busca maximizar benchmarks de razonamiento o corrección, sino la experiencia creativa y la ausencia de alineamiento restrictivo. La model card indica que el modelo funciona con el tokenizador Mistral v7 Tekken y que admite etiquetas think para modo de razonamiento explícito, así como su ausencia. El repositorio ocupa 47,2 GB, lo que es coherente con pesos en precisión alta de un modelo de 24B, aunque el recuento de parámetros no está verificado y no debe inferirse de ahí.

No se dispone de información sobre licencia, idiomas soportados ni pipeline en los metadatos de Hugging Face, y el modelo registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Mistral-Small-3.2-24B-Instruct-2506) |
| Parametros totales | no disponible (el nombre indica 24B; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no confirmadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Se trata de un fine-tune del modelo base `mistralai/Mistral-Small-3.2-24B-Instruct-2506`, por lo que hereda la arquitectura transformer de dicho modelo base, aunque la model card no describe capas, atencion, ventana de contexto ni configuracion de expertos. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF, DPO u otras.

La model card si describe la filosofia de ajuste: el autor prioriza cualidades creativas (escritura, dinamismo, imaginacion), un alineamiento reducido (actitud, moralidad, formato) y, en menor medida, inteligencia (adherencia, conocimiento, percepcion). Se menciona que el modelo funciona con el tokenizador Mistral v7 Tekken y que admite etiquetas think, tanto presentes como ausentes. No se documentan innovaciones tecnicas como decodificacion especulativa, atencion lineal u otras.

## Capacidades

- Generacion de texto creativo: prosa, narrativa y escritura de ficcion, con enfasis declarado en estilo y dinamismo.
- Roleplay: la model card destaca mejora en roleplay, respuestas de longitud adecuada, memoria de detalles y capacidad de introducir elementos relevantes no mencionados explicitamente en el prompt.
- Modo de razonamiento opcional: admite etiquetas think para razonamiento explicito y tambien funciona sin ellas.
- Instrucciones y adherencia al prompt: se menciona como cualidad buscada, aunque no se aportan metricas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Escritura de ficcion y narrativa: el modelo esta ajustado para generar prosa creativa y pliegues narrativos; su capacidad declarada de introducir elementos relevantes no explicitados lo hace adecuado para asistencia en relatos y novelas.
- Roleplay y personajes interactivos: la model card reporta buena calidad de roleplay, con respuestas que se adaptan a cada ficha de personaje y giros de trama; encaja en aplicaciones de entretenimiento conversacional.
- Generacion de dialogos para guiones y videojuegos: su enfasis en estilo y dinamismo permite producir dialogos variados y con voz propia por personaje.
- Asistente creativo sin filtros corporativos: para usuarios que necesitan respuestas sin rechazos ni positividad forzada en contextos de ficcion o temas dificiles.
- Prototipado de experiencias conversacionales: util para evaluar estilos de escritura y comportamiento antes de integrar un modelo en un producto de entretenimiento.
- Generacion de texto con modo de razonamiento opcional: al admitir etiquetas think, puede usarse en tareas que requieran un paso de deliberacion previa y tambien en generacion directa sin ella.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 47,2 GB en safetensors, lo que sugiere pesos en precision alta, pero no se confirma el formato exacto ni la cuantizacion.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se confirman integraciones con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cydonia 24B v4.3 | no disponible (nombre indica 24B) | no disponible | Creativo, roleplay, sin alineamiento | no disponible | Hugging Face |
| Mistral-Small-3.2-24B-Instruct-2506 | no disponible | no disponible | Instructivo general | no disponible | Hugging Face (modelo base) |
| Cydonia 24B v4.2.0 | no disponible | no disponible | Creativo, roleplay | no disponible | No confirmada en la informacion |

La comparativa se limita a los modelos mencionados en la informacion proporcionada. No se dispone de datos de rendimiento ni de especificaciones detalladas de las alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado; al ser un modelo orientado a creatividad, la fidelidad factual no es su prioridad declarada.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia para uso comercial: la licencia no esta indicada en los metadatos, por lo que no puede confirmarse su uso comercial.
- Caveats para produccion: la model card advierte de que el modelo "podria rechazar o ser mas positivo" en algunas respuestas; el recuento de parametros no esta verificado; el modelo registra 0 descargas y 0 likes, lo que indica ausencia de validacion comunitaria; no hay benchmarks publicados.

## Enlaces

- Hugging Face: https://huggingface.co/dainedwards747/Cydonia-24B-v4.3
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- Perfil del autor en Hugging Face: https://huggingface.co/TheDrummer
- Discord de BeaverAI: https://discord.gg/BeaverAI
- Enlaces del autor: https://linktr.ee/thelocaldrummer
- Patreon: https://www.patreon.com/TheDrummer
