# BurnyCoder/fastgrok-s2-lion-rowclip-nanda1l-p113

## Resumen
BurnyCoder/fastgrok-s2-lion-rowclip-nanda1l-p113 es un checkpoint de un transformer de juguete entrenado para estudiar el fenomeno del grokking en la tarea de suma modular (mod 113), dentro del proyecto "Faster Grokking of Modular Addition in Toy Transformers" de Libor "Burny" Burian (Hypercurious Lab). No es un modelo de proposito general: es un artefacto de investigacion de interpretabilidad mecanica, con tan solo 226.048 parametros y una arquitectura de una sola capa (nanda_1l, d_model=128, 4 cabezas).

El checkpoint corresponde al run S2-02 con el metodo Lion + RowClip (c=4.0, lr=1e-3, wd=0.1) y perdida log1p-CE, semilla 101, sobre un fraccion de entrenamiento del 30% del espacio total de pares. Alcanza una precision final de entrenamiento del 99.84% y de test del 99.02%, lo que lo convierte en una referencia util para estudiar circuitos de suma modular y protocolos de generalizacion con regularizacion por filas.

Su relevancia es metodologica: documenta metricas verificadas de tiempo hasta generalizacion (T_train99=250 pasos; T_first95, T_first99, T_sustained95 y T_sustained99 marcados como no disponibles o DNF), lo que permite comparar estrategias de optimizacion y regularizacion en estudios de grokking reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 1 capa (nanda_1l), d_model=128, 4 cabezas |
| Parametros totales | 226.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (tarea de suma modular de cadena fija) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision estándar) |
| Idiomas soportados | no disponible (modelo numerico/simbolico, no linguistico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoint de entrenamiento) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura transformer de una sola capa con dimension de modelo 128 y 4 cabezas de atencion, siguiendo la configuracion nanda_1l usada en los estudios clasicos de suma modular. La tarea es mod_add_nanda con modulo 113 y fraccion de entrenamiento 0.3, es decir, entrena con el 30% de los pares y generaliza al 70% restante.

El entrenamiento usa el optimizador Lion con una regularizacion RowClip simetrica (c=4.0), learning rate 1e-3, weight decay 0.1 y perdida log1p-CE. T_registro: T_train99=250 pasos, con T_first95, T_first99, T_sustained95 y T_sustained99 declarados como None o DNF (no alcanzados), y un tiempo de 12.542 ms por paso. El checkpoint final reporta 99.84% de precision en entrenamiento y 99.02% en test, con 0 colapsos posteriores al cruce (precision de test minima post-cruce no disponible).

## Capacidades
- Aritmetica modular: calcula sumas modulo 113 sobre pares de enteros, con ejemplos verificados como 41+81=9 y 109+26=22 (mod 113).
- Generalizacion fuera de distribucion de pares no vistos: 99.02% de precision en test con solo 30% de datos de entrenamiento.
- Interpretabilidad mecanica: artefacto pensado para extraer y analizar circuitos de suma modular (trigonometria discreta, memorizacion vs. generalizacion).
- Reproducibilidad experimental: configuracion y metricas completas para replicar estudios de grokking con Lion y RowClip.
- No soporta: generacion de lenguaje natural, codigo, vision, audio, tool calling, agentes ni capacidades multilingues.

## Casos de uso
- Investigacion de grokking: usar el checkpoint como linea base para comparar tecnicas de optimizacion (Lion vs. AdamW, regularizacion RowClip vs. weight decay) en la misma tarea y semilla.
- Analisis de circuitos: cargar los pesos para inspeccionar representaciones de Fourier y probar hipotesis sobre el mecanismo de generalizacion en transformers pequenos.
- Validacion de metodos de interpretabilidad: servir como sujeto de prueba para tecnicas automatizadas (deteccion de circuitos, sparse autoencoders, probing) sobre un modelo con comportamiento conocido.
- Docencia en deep learning: demostrar de forma practica el fenomeno de grokking con un modelo de 226.048 parametros entrenable en minutos.
- Benchmarking de infraestructura: medir throughput de entrenamiento (12.542 ms/paso) y probar pipelines de logging de metricas en investigacion.
- Reproduccion de literatura: comparar resultados con el trabajo original de Nanda et al. sobre suma modular, usando el mismo modulo 113 y configuracion nanda_1l.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision final de entrenamiento | 99.84% |
| Precision final de test | 99.02% |
| T_train99 (pasos) | 250 |
| T_first95 / T_first99 | no disponible / no disponible |
| T_sustained95 / T_sustained99 | DNF / DNF |
| Tiempo por paso | 12.542 ms |
| Colapsos post-cruce (<95%) | 0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, dado que el modelo no es de proposito general. La model card incluye 8 ejemplos held-out con prediccion correcta y probabilidad top-1 de 1.0000 en todos ellos.

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB; el modelo tiene 226.048 parametros y el checkpoint ocupa 0.0 GB segun el repo.
- GPU recomendadas: cualquier GPU consumer o incluso CPU es suficiente; no requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer: si, desde integradas hasta RTX 3060/4090 sin problema.
- Opciones de despliegue: ejecucion directa con PyTorch; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en inferencia; en entrenamiento se reportan 12.542 ms/paso.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastgrok-s2-lion-rowclip-nanda1l-p113 | 226.048 | Suma modular (mod 113) | no disponible | MIT | Hugging Face |
| nanda_1l (referencia Nanda et al.) | ~similar (orden 10^5) | Suma modular (mod 113) | no disponible | no disponible | Repositorios de investigacion |
| Otros checkpoints fastgrok del mismo autor | no disponible | Suma modular | no disponible | MIT | GitHub BurnyCoder |

No se dispone de datos de rendimiento comparativo con alternativas en la informacion proporcionada; la comparacion se limita a categoria, tamano y proposito.

## Limitaciones y advertencias
- Modelo de investigacion: no es adecuado para produccion ni para tareas de lenguaje, codigo o vision.
- Dominio extremadamente restringido: solo resuelve sumas modulo 113 en el formato de la tarea mod_add_nanda.
- Riesgo de alucinacion: no aplica en el sentido habitual; puede dar respuestas erroneas fuera de la distribucion de pares de la tarea.
- Metricas de generalizacion sostenida (sustained95/sustained99) marcadas como DNF, por lo que no hay garantia de estabilidad a largo plazo mas alla del checkpoint final.
- Sin datos de cuantizacion, contexto ni idiomas; no asumir comportamiento de transformers de proposito general.
- Licencia MIT permite uso comercial, pero el modelo no tiene aplicacion comercial practica identificada.

## Enlaces
- Hugging Face: https://huggingface.co/BurnyCoder/fastgrok-s2-lion-rowclip-nanda1l-p113
- Repositorio de codigo: https://github.com/BurnyCoder/faster-grokking-of-modular-addition-in-toy-transformer
