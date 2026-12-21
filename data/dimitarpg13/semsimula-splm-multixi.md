# dimitarpg13/semsimula-splm-multixi

## Resumen

Multi-Xi SPLM (Scalar-Potential Language Model) es un modelo de lenguaje autorregresivo desarrollado por Dimitar P. Gueorguiev (investigador independiente) dentro del marco "Semantic Simulation". A diferencia de los transformers, no utiliza atencion: la dinamica de generacion del siguiente token se deriva del gradiente de un unico campo escalar de energia aprendido, V_theta, lo que convierte la inferencia en un flujo de Euler-Lagrange amortiguado sobre una variedad con geometria riemanniana (metrica de Jacobi).

La variante Multi-Xi sustituye el resumen causal de media acumulada del SPLM base por K=4 canales de media movil exponencial causal (EMA) con escalas de decaimiento aprendibles, proporcionando al potencial escalar un resumen multirresolucion del pasado y mitigando el cuello de botella de rango 1 del modelo base. El modelo tiene 16.539.911 parametros, dimension oculta de 256 y 8 pasos de integracion, y esta entrenado sobre TinyStories en ingles.

Su relevancia es principalmente de investigacion: explora una alternativa no-transformer, sin atencion y con memoria constante en inferencia, basada en mecanica lagrangiana y modelos basados en energia, con una perplexity de validacion declarada de 11,51 en TinyStories.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ScalarPotentialLMSARFMassLNMultiXi (modelo lagrangiano conservativo, no-transformer, sin atencion) |
| Parametros totales | 16.539.911 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria pytorch; repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo procesa los tokens de entrada mediante embedding E[x] mas codificacion posicional y ejecuta L=8 pasos de integracion. En cada paso calcula K=4 canales EMA causales xi^(k)_t = sum_{s<=t} W_k[t,s] * h_s con alfas aprendibles inicializadas en [0.25, 0.5, 0.75, 0.95]; evalua un potencial escalar V_theta sobre la concatenacion [xi_1..xi_K, h] (dimension de entrada (K+1)*d = 1280) mediante un MLP de 3 capas con anchura 1024; obtiene la fuerza conservativa f = -grad_h V_theta por autograd de PyTorch; y aplica un paso de Euler semi-implicito amortiguado con masa por token (modelo logfreq, tabla de sorpresa congelada) y amortiguamiento gamma = 0,30, seguido de LayerNorm. Los logits se calculan como h @ E^T con embeddings atados.

Las propiedades de diseno destacadas son: conservatividad global (todas las fuerzas derivan de grad V_theta), un unico potencial compartido entre todos los pasos de integracion, calculo de fuerzas nativo por autograd y ausencia de primitiva de atencion. La model card advierte que el amortiguamiento efectivo leido de la energia cinetica entre capas difiere del valor almacenado (0,30) y que la descomposicion equivalente no se ha ejecutado sobre este checkpoint; un valor efectivo de 0,033 atribuido a LayerNorm se cito anteriormente pero no fue medido en este modelo.

Los datos de entrenamiento corresponden al dataset roneneldan/TinyStories. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto autorregresiva en ingles.
- Modelado de lenguaje sobre el dominio de TinyStories (narrativas infantiles sencillas).
- Inferencia con memoria constante: sin atencion ni cache KV de crecimiento cuadratico, la huella de memoria no escala con la longitud de la secuencia.
- Dinamica conservativa con interpretacion fisica: la trayectoria de inferencia conserva un Hamiltoniano bien definido salvo el amortiguamiento controlado.
- Resumen multirresolucion del contexto mediante 4 canales EMA con escalas de decaimiento aprendibles.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponible (solo ingles declarado).

## Casos de uso

- Investigacion en arquitecturas alternativas al transformer: el modelo sirve como banco de pruebas para estudiar dinamicas lagrangianas, potenciales escalares y geometria riemanniana aplicadas al modelado de lenguaje, con un checkpoint pequeno (16,5 M de parametros) y entrenable en recursos modestos.
- Experimentos de memoria constante en inferencia: adecuado para validar escenarios donde la ausencia de cache KV reduce la memoria por secuencia, por ejemplo comparativas de consumo frente a transformers pequenos en secuencias largas.
- Generacion de cuentos infantiles en ingles: al estar entrenado en TinyStories, puede generar narrativas cortas y coherentes dentro de ese dominio acotado.
- Ensenanza y divulgacion de modelos basados en energia: su formulacion explicita (potencial, fuerza, paso de Euler amortiguado) permite ilustrar mecanica lagrangiana aplicada al aprendizaje profundo en cursos y articulos.
- Estudio de la metrica de Jacobi y geodesicas: el modelo permite analizar la geometria del espacio de estados ocultos y su relacion con la calidad de la generacion.
- Prototipado de modelos fisicamente informados: util como base para experimentos de physics-informed ML donde se requiere una dinamica conservativa por construccion.
- Evaluacion de tecnicas de resumen de contexto por EMA: los K=4 canales con alfas aprendibles permiten estudiar representaciones multirresolucion del historial sin atencion.

## Benchmarks y rendimiento

| Modelo | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| semsimula-splm-multixi | TinyStories (validation) | Perplexity | 11,51 | No |

Los resultados proceden del model-index declarado por el autor. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 16,5 M de parametros en precision completa (fp32) los pesos ocupan aproximadamente 66 MB, y el repo completo pesa 0,1 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer (por ejemplo RTX 3060, RTX 4090) es suficiente; no se requiere hardware de centro de datos (A100, H100).
- Cabe en GPU consumer: si, en practicamente todas, e incluso en CPU.
- Opciones de despliegue: la model card solo declara la libreria pytorch y el codigo fuente en el repositorio del autor; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semsimula-splm-multixi | 16,5 M | no disponible | Perplexity 11,51 en TinyStories (validation) | CC-BY-4.0 | Hugging Face (82 descargas) |
| SPLM base (misma familia) | no disponible | no disponible | inferior al Multi-Xi segun la model card (cuello de botella de rango 1) | no disponible | repositorio del autor |
| Transformers pequenos entrenados en TinyStories | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos comparativos con alternativas concretas de la misma categoria (mismo tamano o misma tarea).

## Limitaciones y advertencias

- Dominio muy restringido: entrenado solo en TinyStories (ingles), por lo que su utilidad fuera de narrativas infantiles simples es limitada.
- Solo ingles declarado; no hay soporte multilingue.
- Riesgo de alucinacion: como todo modelo generativo, puede producir texto incoherente o inventado, especialmente fuera de su dominio de entrenamiento.
- Amortiguamiento efectivo no verificado: la model card indica que el valor efectivo de amortiguamiento no se ha medido sobre este checkpoint y que una cifra previa (0,033) no fue medida en este modelo.
- Longitud de contexto no disponible: se desconoce la ventana maxima soportada.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero no se ofrecen garantias ni condiciones adicionales de seguridad.
- Modelo de investigacion con 82 descargas y 0 likes: sin validacion externa ni resultados de benchmarks verificados (el unico resultado declarado tiene verified: false).
- No hay soporte documentado de cuantizacion, tool calling ni despliegue en servidores de inferencia estandar.
- La model card original esta truncada en la informacion disponible, por lo que podrian existir secciones adicionales de riesgos y sesgos no recogidas aqui.

## Enlaces

- Hugging Face: https://huggingface.co/dimitarpg13/semsimula-splm-multixi
- Paper (DOI): https://doi.org/10.5281/zenodo.19712427
- Repositorio: https://github.com/dimitarpg13/semsimula-paper
- Codigo fuente del modelo: https://github.com/dimitarpg13/semsimula-paper/blob/main/notebooks/conservative_arch/multixi/model_multixi.py
- Nota sobre LayerNorm y lecturas previas: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/layernorm/Earlier_Readings_Reconciled.md
- Dataset: https://huggingface.co/datasets/roneneldan/TinyStories
- Licencia: https://creativecommons.org/licenses/by/4.0/
