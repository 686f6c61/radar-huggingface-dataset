# dasaem/virtuosonet

## Resumen

VirtuosoNet (HAN+GRU) es un sistema de interpretación pianística artificial que lee una partitura en formato MusicXML y genera una interpretación expresiva en MIDI con timing, dinámica y articulación humanizados. Lo desarrolla el investigador Dasaem Jeong y su equipo, y los pesos publicados corresponden a la variante HAN+GRU presentada a RenCon 2025, donde obtuvo el primer puesto en la evaluación final.

A diferencia de los modelos de lenguaje, no es un transformer generativo de texto: es un modelo jerárquico de música simbólica que combina una red de atención sobre grafos (HAN, basada en el trabajo de Jeong et al. en ICML 2019) con una GRU para modelar la estructura métrica y de frases de la partitura. El modelo no genera notas nuevas, sino que transforma una partitura dada en una performance expresiva plausible.

Es relevante ahora por la escasez de pesos preentrenados abiertos en el dominio de la interpretación musical expresiva y por su resultado competitivo en RenCon 2025. El modelo es pequeño (repo de 0,4 GB con checkpoints), se distribuye bajo Apache 2.0 y está pensado para investigación en MIR (Music Information Retrieval) y para herramientas de renderizado expresivo de partituras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HAN (atención sobre grafos de partitura) + GRU jerárquica |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre piezas completas de partitura, sin ventana fija documentada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (dominio musical; entrada MusicXML, salida MIDI) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`checkpoint_best.pt`, `checkpoint_last.pt`) + configuración YAML |

## Arquitectura y entrenamiento

El modelo sigue la línea de VirtuosoNet (ISMIR 2019): una red jerárquica que procesa la partitura a nivel de nota, compás y frase, combinando una codificación de la partitura como grafo musical (trabajo ICML 2019) con una GRU que captura dependencias secuenciales y de largo alcance entre compases y frases. La variante publicada, HAN+GRU, integra la atención sobre el grafo de la partitura con la recurrencia para predecir parámetros expresivos (desviaciones de tempo, dinámica y articulación) que se aplican sobre la secuencia MIDI.

El entrenamiento se realizó con ficheros MIDI de interpretaciones del Yamaha e-Competition y partituras MusicXML recopiladas de MuseScore o transcritas por los autores: 226 piezas de 16 compositores y 1.052 interpretaciones. Los datos de entrenamiento no se incluyen en el repositorio. No se documenta en la model card el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de este dominio.

## Capacidades

- Generación de interpretación expresiva en MIDI a partir de una partitura MusicXML.
- Modelado de timing (rubato, desviaciones de tempo), dinámica y articulación a nivel de nota, compás y frase.
- Codificación de la estructura musical mediante grafo (notas, compases, frases) y atención jerárquica.
- Condicionamiento por compositor mediante el parámetro `--composer` en la inferencia.
- Procesamiento de piezas completas de piano simbólico (no audio).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso en el sentido de los LLM.
- No tiene capacidades multilingües ni de visión/audio: trabaja exclusivamente con música simbólica.

## Casos de uso

- Renderizado expresivo de partituras: dado un MusicXML, generar un MIDI con interpretación humanizada para escuchar o distribuir la obra sin intérprete humano.
- Investigación en MIR: línea base reproducible para estudiar modelado de expresión musical, comparación de arquitecturas jerárquicas y evaluación en retos como RenCon.
- Herramientas de notación y edición musical: integración en editores o plataformas (tipo MuseScore) para previsualizar cómo sonaría una partitura con expresión realista.
- Generación de datasets aumentados: producir múltiples interpretaciones expresivas de una misma partitura para entrenar otros modelos o para evaluación perceptual.
- Educación musical: generar versiones de referencia con dinámica y rubato para que estudiantes comparen su interpretación con una versión expresiva automática.
- Producción musical y bandas sonoras: obtener borradores MIDI expresivos que luego se editan o se usan con librerías de samples de piano.
- Evaluación de sistemas generativos de performance: usar los pesos como referencia en competiciones o benchmarks de interpretación expresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos en la información disponible. La model card únicamente indica que la variante HAN+GRU quedó en primer puesto en la evaluación final de RenCon 2025 (arXiv:2605.02059), sin detallar métricas ni puntuaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio completo ocupa 0,4 GB, por lo que el modelo cabe holgadamente en cualquier GPU consumer con 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna (RTX 3060 o superior, A100/H100 no necesarias); también es viable en CPU para piezas individuales.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas actuales e incluso en hardware modesto.
- Opciones de despliegue: inferencia vía el paquete Python del repositorio de GitHub (`python -m virtuoso`), con checkpoints PyTorch y configuración YAML. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este dominio).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Licencia | Disponibilidad |
|---|---|---|---|---|
| VirtuosoNet (HAN+GRU) | HAN + GRU jerárquica | MusicXML → MIDI expresivo | Apache 2.0 | Pesos en Hugging Face |
| VirtuosoNet original (ISMIR 2019) | RNN jerárquica | MusicXML → MIDI expresivo | No especificada en la información | Código en GitHub del autor |
| Modelos de performance expresiva tipo RenCon | Varía (RNN, transformers) | Partitura → performance | Varía | No disponible en la información |

No se dispone de datos de benchmarks comparativos entre estos sistemas en la información proporcionada.

## Limitaciones y advertencias

- Dominio restringido a piano solista y música simbólica; no procesa audio ni otros instrumentos de forma documentada.
- Entrenado con un corpus limitado (226 piezas, 16 compositores, 1.052 interpretaciones), lo que puede limitar la generalización a estilos, épocas o compositores poco representados.
- Riesgo de interpretaciones poco idiomáticas o estilísticamente inconsistentes en obras alejadas de la distribución de entrenamiento.
- El condicionamiento por compositor requiere indicar el nombre manualmente; no se documenta cobertura completa de compositores.
- No es un modelo de lenguaje: no admite prompts en lenguaje natural ni razonamiento simbólico general.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento originales (Yamaha e-Competition, MuseScore) si se redistribuyen derivados.
- No se documentan sesgos sociales (no aplica), pero sí posibles sesgos estilísticos derivados del corpus.
- Para producción, verificar la calidad de la entrada MusicXML (digitaciones, articulaciones, dinámicas explícitas) porque afecta directamente a la salida.

## Enlaces

- Hugging Face: https://huggingface.co/dasaem/virtuosonet
- Repositorio de código: https://github.com/jdasam/virtuosoNet
- Paper RenCon 2025: https://arxiv.org/abs/2605.02059
- Paper VirtuosoNet (ISMIR 2019): Jeong, Kwon, Kim, Lee, Nam — "VirtuosoNet: A Hierarchical RNN-based System for Modeling Expressive Piano Performance"
- Paper grafo musical (ICML 2019): Jeong, Kwon, Kim, Nam — "Graph Neural Network for Music Score Data and Modeling Expressive Piano Performance"
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
