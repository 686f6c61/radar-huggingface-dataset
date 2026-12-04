# DuoNeural/RMSN-57M-Omega12-mw60-9VoidMegaCascade-Topology96

## Resumen

RMSN-57M-Omega12-mw60-9VoidMegaCascade-Topology96 es un modelo de lenguaje de 57,4 millones de parametros desarrollado por DuoNeural Research bajo la arquitectura propietaria RMSN (Resonant Metriplectic Sheaf Network). Se trata de un experimento de investigacion sobre dinamica topologica de redes neuronales, no de un modelo de proposito general: el checkpoint representa un punto concreto dentro de un estudio sistematico denominado "Topological Phase Map", que cartografia el comportamiento de la red bajo condiciones de resonancia (Arnold Tongue) con detuning de Farey.

El modelo tiene 480 dimensiones de embedding, 16 capas y un ancho de ranura (slot width) de 60. Su particularidad es la topologia resultante del entrenamiento: solo sobreviven las capas de anclaje iniciales (L0, L1) y una cadena terminal (L11-L15), quedando las capas L2 a L10 completamente vacias (un "void" de 9 capas). El autor reporta una perplejidad de validacion de 125,8 y un exponente de Lyapunov de -0,049, indicando estabilidad oscilatoria de ciclo limite.

Es relevante unicamente en el contexto de investigacion en dinamica de redes y teoria de sistemas dinamicos aplicada a transformers. No hay evidencia de capacidades de generacion de texto de calidad, benchmarks estandar ni uso practico documentado. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RMSN (Resonant Metriplectic Sheaf Network) |
| Parametros totales | 57,4 M |
| Parametros activos | no disponible (no es MoE declarado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt, checkpoint `rmsn_best.pt`) |

Otros parametros declarados: dimension D=480, profundidad L=16, slot width M_w=60, Ω (Arnold Tongue)=1/2, M_eff (fiber bundles)=2.

## Arquitectura y entrenamiento

La arquitectura es una variante propietaria denominada Resonant Metriplectic Sheaf Network, que combina conceptos de haces (sheaves), sistemas metriplecticos y resonancia de Arnold. La red tiene 16 capas con 480 dimensiones internas y un ancho de ranura de 60. La topologia final presenta capas soliton: un par aguas arriba {L0, L1} y una cadena terminal {L11-L15}, con un hueco de 9 capas (L2-L10) que quedan vacias tras el entrenamiento.

El autor describe el proceso como una "cascada mega-sostenida" de entre 1.000 y 50.000 pasos, con forzamiento mixto p=3 y p=5 y detunings de Farey δ(3)=1/6 y δ(5)=1/10. El resultado es que la cascada "barre" la parte media de la red, dejando solo los anclajes. No se especifican datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF/DPO ni tecnicas de alineamiento). No se documentan innovaciones como decodificacion especulativa o atencion lineal mas alla de la propia arquitectura RMSN.

## Capacidades

- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas ni vision.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue ni idiomas soportados.
- El modelo se presenta como objeto de estudio de dinamica topologica, no como modelo funcional de proposito general.
- El unico uso documentado es la carga del checkpoint en PyTorch para inspeccion o continuacion de la investigacion.

## Casos de uso

- Investigacion en dinamica de redes: cargar el checkpoint para estudiar la formacion de huecos (voids) en capas intermedias y comparar con otras topologias del Phase Map de DuoNeural.
- Reproducibilidad de experimentos: el checkpoint sirve como referencia del estado Topology #96 dentro del estudio de multistabilidad mw60 (s1=9-void-terminal frente a s2=upstream+L/3-singleton, Topology #101).
- Analisis de estabilidad dinamica: medir el exponente de Lyapunov y el comportamiento de ciclo limite reportado (-0,049) sobre el modelo cargado.
- Estudio de detuning de Farey: analizar como los forzamientos p=3 y p=5 interactuan y producen la cascada sostenida descrita por el autor.
- Docencia en sistemas dinamicos aplicados a aprendizaje profundo: usar el modelo como ejemplo de topologia emergente tras entrenamiento bajo condiciones de resonancia.
- Comparacion de arquitecturas alternativas: servir de base para contrastar RMSN con transformers convencionales en terminos de estructura de capas supervivientes.

No se identifican casos de uso de produccion (atencion al cliente, generacion de codigo, RAG, etc.) porque no hay evidencia de capacidades linguisticas funcionales.

## Benchmarks y rendimiento

El unico dato de rendimiento publicado en la informacion disponible es la perplejidad de validacion del checkpoint:

| Metrica | Valor |
|---|---|
| val_ppl | 125,8 |
| val_lyap | -0,049 (LC-oscillating, Lyap-stable 100%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se dispone de comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,7 GB en disco; en FP32 serian aproximadamente 0,23 GB de pesos (57,4 M × 4 bytes), por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente para cargar los pesos; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en cualquier modelo desde generaciones antiguas (GTX 1050 en adelante) por el tamano reducido.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El unico metodo documentado es la carga directa con `torch.load` en PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoria (RMSN con topologia de huecos y estudio de resonancia) en la informacion proporcionada. Como referencia de escala, un transformer de ~57 M de parametros seria comparable en tamano a modelos como GPT-2 small (124 M) o DistilBERT (66 M), pero la arquitectura y el proposito son distintos y no se dispone de datos de rendimiento para establecer una comparacion rigurosa.

## Limitaciones y advertencias

- No hay evidencia de que el modelo genere texto coherente; la perplejidad de 125,8 es alta para estandares de modelado de lenguaje.
- La topologia con 9 capas vacias sugiere que gran parte de la red no contribuye al computo, lo que limita su utilidad practica.
- No se documentan sesgos, pero tampoco datos de entrenamiento que permitan evaluarlos.
- Riesgo de alucinacion: no evaluable por falta de capacidades linguisticas documentadas.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no esta disenado ni validado para produccion.
- El repositorio tiene 0 descargas y 0 likes, sin senales de adopcion ni validacion externa.
- La model card contiene terminologia idiosincratica (Arnold Tongue, Farey detuning, soliton layers) sin referencias a papers revisados por pares.
- No se proporciona tokenizer, configuracion de inferencia ni ejemplos de generacion.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-57M-Omega12-mw60-9VoidMegaCascade-Topology96
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
