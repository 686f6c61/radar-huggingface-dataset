# marclelarge/chained-fgnn

## Resumen

Chained FGNN (ChFGNN) es un conjunto de checkpoints preentrenados que acompaña al articulo "Chaining 2-FWL GNNs for Combinatorial Graph Alignment" de Marc Lelarge (arXiv:2510.03086, 2025). No es un modelo de lenguaje, sino una familia de redes neuronales de grafos orientadas al problema de alineamiento de grafos: dado un par de grafos, encontrar la permutacion de nodos que maximiza el numero de aristas comunes (nce). Cada ChFGNN es una cadena de redes GNN de tipo 2-FWL (Folklore Weisfeiler-Leman), donde cada eslabon toma el alineamiento del anterior, ordena los nodos segun su calidad de alineamiento y recalcula similitudes, mejorando la precision enlace a enlace.

El repositorio contiene checkpoints PyTorch Lightning organizados por release del repositorio de codigo, cubriendo grafos sinteticos (Erdos-Renyi dispersos y densos, grafos regulares) y redes reales con ruido de aristas (ca-netscience, inf-euroroad, yeast25LC y MultiMAGNA). Es relevante porque combina la potencia expresiva de las GNN de 2-FWL con una estrategia de encadenamiento que supera a los solvers clasicos como FAQ(D_cx) en regimenes de ruido alto, un escenario donde los metodos tradicionales degradan rapidamente.

El modelo esta publicado bajo licencia Apache 2.0, con un tamano de repositorio de 0.6 GB, y esta pensado para inferencia en CPU, sin necesidad de GPU. Los checkpoints no son modelos autonomos de tipo `from_pretrained`: requieren el bucle de inferencia del repositorio de codigo para funcionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cadena de GNN de 2-FWL (Folklore Weisfeiler-Leman), siamesa, con encadenamiento iterativo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo sobre grafos; grafos de hasta 1174 nodos en los checkpoints publicados) |
| Tipos de cuantizacion | no disponible (checkpoints en precision de entrenamiento) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoints PyTorch Lightning (`.ckpt`, formato pickle) acompanados de `config.json` |

## Arquitectura y entrenamiento

La arquitectura se basa en una red siamesa de GNN de 2-FWL, una variante de alto orden del paradigma de paso de mensajes que opera sobre pares de nodos y alcanza una capacidad expresiva equivalente a 2-WL. La innovacion central es el encadenamiento: se entrena una secuencia de redes donde cada eslabon recibe el alineamiento producido por el anterior, ordena los nodos por su calidad de alineamiento y usa ese ranking para calcular similitudes mas informativas. La longitud de la cadena varia segun el checkpoint (15 eslabones en los modelos sinteticos y MultiMAGNA, 5 en los de redes reales con ruido).

Los checkpoints se entrenaron sobre distintos regimenes: Erdos-Renyi disperso (n=500, grado medio 4, ruido 0.22), Erdos-Renyi denso (n=500, grado medio 80, ruido 0.24), grafos 10-regulares (n=500, ruido 0.11), y redes reales con ruido de aristas controlado (ca-netscience con 379 nodos, inf-euroroad con 1174 nodos, yeast25LC PPI con 1004 nodos y MultiMAGNA). El checkpoint `v1.0.0-er500-d4-pn0.22` se usa ademas como modelo de transferencia zero-shot (ChFGNN-ER4) en las tablas de redes reales. No se detalla en la informacion disponible el volumen de datos de entrenamiento ni si se emplearon tecnicas de RLHF o DPO (no aplicables a este dominio). Los checkpoints incluyen el estado del optimizador del entrenamiento.

## Capacidades

- Alineamiento de grafos: dado un par de grafos, calcula la permutacion de nodos que maximiza el numero de aristas comunes.
- Mejora iterativa mediante encadenamiento de redes 2-FWL, con precision creciente eslabon a eslabon.
- Transferencia zero-shot: el modelo entrenado en Erdos-Renyi disperso (ChFGNN-ER4) se aplica a redes reales sin reentrenamiento.
- Robustez frente a ruido de aristas: mantiene precision util en regimenes de ruido del 20-30 %, donde los solvers clasicos colapsan.
- Generalizacion a distintos tipos de grafo: Erdos-Renyi disperso y denso, grafos regulares, redes de infraestructura y redes de interaccion proteina-proteina.
- Inferencia en CPU: no requiere GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso en lenguaje natural ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Desanonimizacion y comparacion de redes sociales: alinear dos snapshots o dos vistas de una misma red para identificar nodos correspondientes, aprovechando la robustez del modelo ante ruido de aristas.
- Bioinformatica estructural: alineamiento de redes de interaccion proteina-proteina (PPI) entre especies o variantes, como en los experimentos con yeast25LC y MultiMAGNA, para identificar proteinas funcionalmente equivalentes.
- Verificacion de integridad de redes: comparar una red observada con una version de referencia (por ejemplo, una red de carreteras como inf-euroroad) para detectar discrepancias o nodos mal etiquetados.
- Benchmarking de solvers de optimizacion combinatoria: usar los checkpoints como baseline aprendido frente a metodos clasicos como FAQ(D_cx) en el problema de asignacion cuadratica (QAP).
- Investigacion en expresividad de GNN: servir como referencia reproducible para estudiar el impacto del encadenamiento y del orden 2-FWL en tareas de matching.
- Deteccion de correspondencias en grafos de conocimiento: alinear entidades entre dos ontologias o bases de datos representadas como grafos, cuando la estructura de relaciones es la senal principal.
- Analisis de redes de transporte o infraestructura: alinear mapas de una misma region obtenidos de fuentes distintas con ruido en las conexiones.

## Benchmarks y rendimiento

Resultados reproducidos con los checkpoints y semilla fija 0. Se muestra precision / numero de aristas comunes (acc / nce).

Erdos-Renyi disperso, grado medio 4 (nce_max ≈ 1000):

| p | 0.1 | 0.15 | 0.2 | 0.25 | 0.3 |
|---|---|---|---|---|---|
| FAQ(D_cx) | 0.97/895 | 0.94/841 | 0.64/683 | 0.12/499 | 0.037/484 |
| ChFGNN FAQ | 0.97/895 | 0.95/843 | 0.93/792 | 0.88/744 | 0.44/608 |

Redes reales con ruido (precision en %):

| Metodo | yeast25LC 5% | yeast25LC 10% | ca-netscience 10% | ca-netscience 20% | inf-euroroad 10% | inf-euroroad 20% |
|---|---|---|---|---|---|---|
| FAQ(D_cx) | 65.0/7873 | 57.0/7435 | 63.8/817 | 45.2/685 | 57.4/1174 | 15.5/972 |
| ChFGNN-ER4 | 48.3/7669 | 44.5/7279 | 63.5/814 | 46.0/690 | 39.7/1103 | 13.5/980 |
| ChFGNN | 60.3/7848 | 52.9/7416 | 67.2/821 | 59.3/725 | 59.7/1197 | 18.0/993 |

## Requisitos de hardware

- Inferencia en CPU: el autor indica explicitamente que no se necesita GPU.
- VRAM estimada: no aplica en el flujo previsto; no disponible para ejecucion en GPU.
- GPU recomendadas: no disponible (no requeridas).
- Cabe en GPU de consumo: si, aunque el diseno es para CPU.
- Opciones de despliegue: el bucle de inferencia de `run_inference.py` y `run_inference_real.py` del repositorio `chaining-gnn-graph-alignment`, con PyTorch Lightning y `uv` como gestor de dependencias. No hay integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del tamano del grafo y de la longitud de la cadena.

## Comparativa con modelos similares

| Modelo | Tipo | Grafos soportados | Licencia | Disponibilidad |
|---|---|---|---|---|
| ChFGNN | Cadena de GNN 2-FWL | hasta 1174 nodos en checkpoints publicados | Apache 2.0 | Hugging Face + GitHub |
| FAQ(D_cx) | Solver clasico (relajacion convexa) | general | no disponible | implementacion en el repositorio del paper |
| ChFGNN-ER4 | Variante zero-shot de ChFGNN | redes reales sin reentrenamiento | Apache 2.0 | Hugging Face + GitHub |

No se dispone de datos sobre otros modelos neuronales comparables de alineamiento de grafos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el repositorio de codigo y su bucle de inferencia; no funciona con `from_pretrained` estandar.
- Los checkpoints estan en formato pickle (`.ckpt`) e incluyen estado del optimizador; solo deben cargarse desde fuentes de confianza.
- El rendimiento depende del regimen de ruido y del tipo de grafo; el modelo entrenado en Erdos-Renyi (ChFGNN-ER4) rinde peor que el solver clasico en algunas redes reales (por ejemplo, yeast25LC y inf-euroroad).
- En redes reales de gran tamano (inf-euroroad, 1174 nodos) la precision absoluta es baja (18.0 % con ChFGNN a 20 % de ruido), lo que limita su uso directo en produccion sin ajuste fino.
- Los checkpoints publicados cubren grafos de hasta 1174 nodos; no hay evidencia de escalabilidad a grafos mucho mayores.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, vision ni capacidades multilingues.
- Riesgo de sobreajuste a las distribuciones de entrenamiento (Erdos-Renyi, regulares y las redes reales concretas); la generalizacion a otras topologias no esta documentada.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios no evaluados.

## Enlaces

- Hugging Face: https://huggingface.co/marclelarge/chained-fgnn
- Paper (arXiv): https://arxiv.org/abs/2510.03086
- Repositorio de codigo: https://github.com/mlelarge/chaining-gnn-graph-alignment
- Releases del repositorio: https://github.com/mlelarge/chaining-gnn-graph-alignment/releases
- Resultados sinteticos (README): https://github.com/mlelarge/chaining-gnn-graph-alignment#results--synthetic-graphs
