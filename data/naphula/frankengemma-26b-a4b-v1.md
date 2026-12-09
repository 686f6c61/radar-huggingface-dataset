# Naphula/FrankenGemma-26B-A4B-v1

## Resumen

FrankenGemma-26B-A4B-v1 es un modelo de lenguaje de tipo merge (fusión de pesos) publicado por el usuario Naphula en Hugging Face. Parte del modelo base google/gemma-4-26B-A4B-it y combina diez modelos derivados adicionales de la misma familia Gemma 4 de 26B con arquitectura Mixture-of-Experts (MoE) y aproximadamente 4B de parámetros activos por token. El resultado es un modelo orientado a escritura creativa, narrativa de ficción, roleplay y generación de tramas, con un sesgo explícito hacia contenido sin censura (uncensored) y temáticas de terror, romance y suspense.

El modelo resuelve el problema de la rigidez y los filtros de seguridad de los modelos instructivos estándar en contextos de escritura creativa adulta y roleplay prolongado. Al fusionar variantes especializadas (algunas con nombres que indican contenido explícito o herejía de alineamiento), el autor busca un equilibrio entre coherencia narrativa, prosa vívida y libertad expresiva, manteniendo la plantilla de chat de Gemma 4 y un contexto heredado del modelo base.

Es relevante ahora porque los merges de la familia Gemma 4 MoE permiten obtener modelos de 26B totales con coste de inferencia de ~4B activos, lo que abarata el despliegue en GPUs de consumo. La licencia declarada es Apache 2.0, aunque el modelo base Gemma tiene su propia licencia de uso que conviene verificar. El repositorio tiene 52 GB en safetensors y solo 28 descargas y 3 likes en el momento de la consulta, lo que indica una adopción muy temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Gemma 4 |
| Parametros totales | 25.999.063.326 (~26B) |
| Parametros activos | ~4B (denominación A4B del modelo base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se asume compatibilidad con cuantizaciones estándar de la comunidad, sin confirmar) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (declarada; el modelo base Gemma tiene términos propios) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un merge de pesos, no un entrenamiento desde cero. Se construye con mergekit (etiqueta mergekit-exp) a partir de once modelos: el base google/gemma-4-26B-A4B-it y diez derivados de la misma arquitectura Gemma 4 MoE de 26B totales y ~4B activos (Gemory-26B-A4B-SOMPOA, Literotica-Writer-26B-A4B-SOMPOA, Erebus-RP-Engine-26B-A4B, Gemma-4-Irrlicht-Untied-26B-A4B, Vesper-26B-A4B-Nocturne, RPBizkit-Gemma4-v2-26B-A4B, Radiant-Dawn-26B-A4B, waifu-heretic-26b-a4b, Merousis-26B-A4B y Dark-Scarlett-v1.0-26B-A4B-Uncensored). La model card no detalla la configuración exacta del merge (método, pesos por modelo, capas afectadas), por lo que no es posible reproducir el proceso con la información disponible.

No se especifican datos de entrenamiento propios: al ser un merge, hereda los datasets de los modelos constituyentes, que a su vez derivan del preentrenamiento y ajuste de Gemma 4. La model card menciona la técnica Supervised Reward Preferencing (SRP) como recomendación para mejorar la calidad del modelo en uso, pero no indica que se haya aplicado durante la construcción. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia arquitectura MoE del base.

## Capacidades

- Generación de texto narrativo y creativo en inglés, con énfasis en prosa vívida y descripciones detalladas.
- Escritura de ficción en múltiples géneros: terror, romance, ciencia ficción, suspense y tramas oscuras.
- Roleplay conversacional multi-turno y continuación de escenas (scene continue).
- Generación de tramas y subtramas (plot generation, sub-plot generation).
- Modo sin censura (uncensored): puede producir contenido violento y erótico explícito según la advertencia del autor.
- Procesamiento de entrada imagen-texto según el pipeline declarado (image-text-to-text), aunque la model card no detalla las capacidades de visión.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: limitadas al inglés según el campo de idiomas.

## Casos de uso

- Escritura de ficción larga: el modelo puede generar capítulos y continuaciones coherentes en géneros como terror o ciencia ficción, aprovechando la fusión de variantes especializadas en narrativa para mantener tono y estilo a lo largo de miles de palabras.
- Roleplay de personajes: adecuado para chatbots de rol con personalidad definida mediante system prompt, gracias a su entrenamiento orientado a RP y a la plantilla de chat de Gemma 4.
- Generación de tramas y subtramas para guionistas: útil como asistente de ideación que propone arcos argumentales y giros en suspense o romance, partiendo de una premisa breve.
- Continuación de escenas en talleres de escritura: permite a autores bloquearse menos ofreciendo continuaciones de un fragmento previo con estilo consistente.
- Creación de contenido narrativo para videojuegos o novelas visuales: puede generar diálogos y descripciones de escena para motores de ficción interactiva, con la advertencia de revisar el contenido generado.
- Prototipado de asistentes de escritura sin filtros: para investigación sobre alineamiento y seguridad, permite estudiar el comportamiento de modelos sin censura en dominios creativos.
- Generación de ficción adulta o de terror explícito: el modelo está diseñado para producir contenido gráfico cuando el system prompt lo permite, algo que los modelos instructivos estándar rechazan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 52 GB solo para pesos (coincide con el tamaño del repo), más overhead de activaciones y caché KV; requiere GPUs de 80 GB (A100, H100) o multi-GPU.
- VRAM estimada en cuantización de 8 bits: en torno a 26-28 GB, viable en una RTX 4090 de 24 GB solo con cuantizaciones más agresivas o con offloading parcial.
- VRAM estimada en cuantización de 4 bits: aproximadamente 13-15 GB, cabe en RTX 4090, RTX 4080 y GPUs de 16 GB o más, siempre que existan pesos GGUF/AWQ publicados (no confirmado).
- GPU recomendadas: A100 80 GB o H100 para precisión completa; RTX 4090 para cuantización 4 bits con contexto moderado.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles según la etiqueta endpoints_compatible; vLLM, llama.cpp, Ollama y TGI no están confirmados para esta arquitectura Gemma 4 MoE concreta.
- Latencia y throughput estimados: no disponibles; al tener ~4B parámetros activos, el coste por token debería aproximarse al de un modelo denso de ese tamaño, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FrankenGemma-26B-A4B-v1 | 26B totales / ~4B activos | no disponible | Escritura creativa y RP sin censura | apache-2.0 | Hugging Face, 28 descargas |
| google/gemma-4-26B-A4B-it | 26B totales / ~4B activos | no disponible | Instructivo general con alineamiento | Términos Gemma | Hugging Face, ampliamente usado |
| 26B-Suite/Literotica-Writer-26B-A4B-SOMPOA | 26B totales / ~4B activos | no disponible | Escritura de ficción adulta | no disponible | Hugging Face, componente del merge |
| Naphula/Erebus-RP-Engine-26B-A4B | 26B totales / ~4B activos | no disponible | Roleplay | no disponible | Hugging Face, componente del merge |

La comparativa se limita a los modelos constituyentes porque no se dispone de datos de rendimiento publicados para FrankenGemma ni para sus alternativas directas. No hay cifras de benchmarks que permitan ordenar los modelos por calidad.

## Limitaciones y advertencias

- Contenido explícito: el autor advierte que el modelo puede generar narrativa violenta y erótica gráfica; requiere ajustar el system prompt y no es apto para aplicaciones dirigidas al público general.
- Sesgos: al ser un merge de modelos entrenados principalmente con datos en inglés y orientados a ficción, es probable que herede sesgos culturales y de género de esos corpus; no se documentan evaluaciones de sesgo.
- Alucinación: no hay datos específicos, pero al ser un modelo orientado a creatividad y sin entrenamiento instructivo estándar, la fiabilidad factual en tareas de conocimiento es baja.
- Idioma: solo inglés declarado; el rendimiento en castellano no está garantizado ni evaluado.
- Licencia: aunque se declara apache-2.0, el modelo base google/gemma-4-26B-A4B-it está sujeto a los términos de uso de Gemma, que pueden imponer restricciones adicionales al uso comercial; conviene revisarlos antes de desplegar en producción.
- Contexto: la longitud de contexto no se especifica en la model card; no se debe asumir la del modelo base sin verificación.
- Madurez: 28 descargas y 3 likes indican un modelo muy reciente y poco validado por la comunidad; no hay informes independientes de calidad.
- Reproducibilidad: la configuración del merge no está documentada, lo que dificulta auditar o reproducir el modelo.
- Plantilla de chat: es obligatorio usar la plantilla de chat de Gemma 4; otros formatos pueden degradar la calidad de forma significativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Naphula/FrankenGemma-26B-A4B-v1
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Componente del merge: https://huggingface.co/26B-Suite/Gemory-26B-A4B-SOMPOA
- Componente del merge: https://huggingface.co/26B-Suite/Literotica-Writer-26B-A4B-SOMPOA
- Componente del merge: https://huggingface.co/Naphula/Erebus-RP-Engine-26B-A4B
- Componente del merge: https://huggingface.co/Nimbz/Gemma-4-Irrlicht-Untied-26B-A4B
- Componente del merge: https://huggingface.co/ReadyArt/Vesper-26B-A4B-Nocturne
- Componente del merge: https://huggingface.co/RicardoEstep/RPBizkit-Gemma4-v2-26B-A4B
- Componente del merge: https://huggingface.co/Sorihon/Radiant-Dawn-26B-A4B
- Componente del merge: https://huggingface.co/limloop/waifu-heretic-26b-a4b
- Componente del merge: https://huggingface.co/lithinnon/Merousis-26B-A4B
- Componente del merge: https://huggingface.co/rakshazi/Dark-Scarlett-v1.0-26B-A4B-Uncensored
- Discusión sobre Supervised Reward Preferencing citada en la model card: https://huggingface.co/MuXodious/gpt-oss-20b-RichardErkhov-heresy/discussions/23
- Paper de referencia citado en los tags (arXiv:2406.11617): https://arxiv.org/abs/2406.11617
- Repositorio de mergekit: https://github.com/arcee-ai/mergekit
