# glvsks/HEGM-KuaiRec-K3

## Resumen

HEGM (Hierarchical Exponential-Gaussian Mixtures) es un modelo de prediccion de distribuciones de tiempo de visualizacion para sistemas de recomendacion de video corto. Lo desarrolla el autor glvsks y se publica como checkpoint preentrenado sobre el conjunto de datos KuaiRec (version big-matrix) con 3 componentes gaussianos en la mezcla. No es un modelo de lenguaje: es un modelo predictivo especializado en estimar cuanto tiempo vera un usuario un video recomendado, combinando una componente exponencial que captura los abandonos rapidos (skips) con una mezcla gaussiana que modela el visionado comprometido, todo ello mediado por una compuerta de salto aprendida.

El modelo se distribuye como checkpoint de PyTorch Lightning (`last.ckpt`) junto con su fichero de configuracion, y esta pensado para reproducir los resultados del paper "Hierarchical Exponential-Gaussian Mixtures for Watch-Time Distribution Prediction" (arXiv:2608.23356). Su relevancia practica esta en que la prediccion del watch-time como distribucion, en lugar de como valor puntual, permite a los sistemas de recomendacion ordenar candidatos con mayor fidelidad y modelar la incertidumbre del comportamiento del usuario.

El repositorio de Hugging Face ocupa 0.0 GB (solo pesos y configuracion), tiene licencia Apache 2.0 y no declara idiomas ni pipeline estandar de transformers. Es un artefacto de investigacion reproducible, no un modelo listo para servir via `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla jerarquica exponencial-gaussiana (HEGM) sobre red neuronal en PyTorch Lightning; no es un transformer |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular/secuencial de recomendacion, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | checkpoint de PyTorch Lightning (`last.ckpt`) + `config.yaml` |

## Arquitectura y entrenamiento

HEGM modela la distribucion del tiempo de visualizacion como una mezcla de dos familias: una componente exponencial que explica los abandonos inmediatos (skips) y una mezcla de K componentes gaussianos que explica el visionado efectivo. Una compuerta de salto aprendida (skip gate) decide la probabilidad de que un usuario abandone antes de comprometerse con el contenido, y el resto de la masa de probabilidad se reparte entre las gaussianas. En esta version K=3, es decir, tres componentes gaussianos mas la exponencial.

El checkpoint se entrena sobre KuaiRec en su release big-matrix, con los splits procesados publicados por el repositorio oficial. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en este dominio). La innovacion tecnica central es la formulacion jerarquica de la mezcla, que separa explicitamente el comportamiento de abandono del de consumo, algo que los modelos de regresion puntual de watch-time no capturan.

## Capacidades

- Prediccion de la distribucion completa del tiempo de visualizacion (watch-time) para pares usuario-video, no solo un valor esperado.
- Modelado explicito de la probabilidad de skip mediante compuerta aprendida.
- Mezcla gaussiana de 3 componentes para el visionado comprometido.
- Evaluacion con metricas de regresion (MSE, MAE) y de ranking (XAUC).
- Reproducibilidad completa: configuracion y splits publicados en el repositorio oficial.
- No soporta tool calling, agentes, generacion de texto, vision ni audio.
- No es multilingue: opera sobre caracteristicas del dataset KuaiRec.

## Casos de uso

- Ordenacion de candidatos en un feed de video corto: el modelo estima la distribucion del watch-time de cada candidato y permite rankear por valor esperado o por percentiles, mejorando la diversidad del feed frente a un regresor puntual.
- Modelado de abandono temprano: la componente exponencial y la compuerta de salto permiten estimar la probabilidad de skip de un video, util para filtrar contenido con alta tasa de abandono antes de servirlo.
- Investigacion academica en recomendacion: punto de partida reproducible para comparar variantes de mezclas (K=2, K=4) y arquitecturas de prediccion distribucional sobre KuaiRec.
- Ajuste fino sobre dominios propios: el checkpoint preentrenado en KuaiRec sirve como inicializacion para reentrenar con datos de otra plataforma, reduciendo el coste de entrenamiento desde cero.
- Estimacion de incertidumbre en la planificacion de inventario publicitario: la distribucion predicha permite calcular intervalos de confianza sobre el tiempo de atencion esperado por impresion.
- Evaluacion offline de politicas de recomendacion: usar la distribucion predicha como estimador del reward para simular el rendimiento de una politica antes de desplegarla.

## Benchmarks y rendimiento

Resultados de este checkpoint en el split de test publicado, segun el repositorio oficial:

| Metrica | Valor |
|---|---|
| MSE (sec²) | 59.2050 |
| MAE (sec) | 4.5223 |
| XAUC | 0.5625 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB, lo que sugiere un modelo pequeno que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte CUDA y PyTorch (RTX 3060 en adelante); no requiere A100 ni H100.
- Cabe en GPU consumer: si, practicamente en cualquier modelo con al menos unos pocos GB de VRAM.
- Despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI; se ejecuta con el repositorio oficial de HEGM (`evaluate.py`) y PyTorch Lightning.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HEGM (K=3) | no disponible | no aplica | MSE 59.2050, MAE 4.5223, XAUC 0.5625 | Apache 2.0 | Hugging Face + GitHub |
| Alternativas de prediccion de watch-time | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion, no un modelo de lenguaje: no genera texto ni responde a prompts.
- Especifico del dataset KuaiRec: el rendimiento fuera de ese dominio no esta validado.
- No es cargable con `transformers.AutoModel.from_pretrained`; requiere el repositorio oficial y los splits procesados.
- La evaluacion depende de los splits publicados (incluido `meta.json`); sin ellos no se puede reproducir.
- Sin datos sobre sesgos: no se documentan sesgos conocidos, pero al entrenarse sobre comportamiento de una plataforma concreta puede heredar sesgos de popularidad y de usuario.
- Riesgo de sobreajuste al dominio: la distribucion aprendida puede no generalizar a otras plataformas o tipos de contenido.
- Licencia Apache 2.0 permite uso comercial, pero no hay garantias de rendimiento en produccion.
- No se declaran idiomas ni capacidades multilingues.

## Enlaces

- Hugging Face: https://huggingface.co/glvsks/HEGM-KuaiRec-K3
- Paper: https://arxiv.org/abs/2608.23356
- Repositorio de codigo: https://github.com/rw404/HEGM
- Configuracion del experimento: https://github.com/rw404/HEGM/blob/main/configs/kuairec_k3.yaml
- Resultados oficiales: https://github.com/rw404/HEGM#results
