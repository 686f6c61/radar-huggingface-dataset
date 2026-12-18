# LJYAI/teacher-alignment

## Resumen

`LJYAI/teacher-alignment` no es un modelo de lenguaje, sino un repositorio de artefactos de investigacion sobre destilacion de conocimiento por alineamiento de caracteristicas. Contiene proyecciones lineales por minimos cuadrados entre los estados ocultos de un profesor congelado (Pythia 410M, checkpoint step10000) y un estudiante (Pythia 160M, checkpoint step10000), junto con las mediciones de una campana de perturbaciones de rango 8 sobre esas proyecciones.

El estudio evalua si la utilidad de una actualizacion de un solo paso SGD (medida como la caida de la NLL de validacion del estudiante) se predice mejor mediante la alineacion de caracteristicas en hold-out o mediante la similitud coseno entre el gradiente de la perdida de caracteristicas y el gradiente del modelo de lenguaje en un lote de quiz. El resultado principal es que el predictor de gradiente correlaciona de forma consistente con la utilidad (Spearman +0.106 a +0.118) mientras que la alineacion de caracteristicas por si sola no lo hace (-0.003 a +0.057), con una diferencia entre ambos de hasta +0.121.

Es relevante para investigadores que trabajan en destilacion de caracteristicas, porque aporta evidencia empirica negativa sobre la hipotesis de que minimizar el error de proyeccion en features es un proxy fiable de la transferencia util, y sugiere que la direccion del gradiente (la "geometria" de la actualizacion) importa mas que la magnitud del error de alineacion. El repositorio no contiene ningun checkpoint de modelo entrenado: cada actualizacion del estudiante fue revertida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de artefactos de investigacion; el estudio usa Pythia 410M como profesor y Pythia 160M como estudiante, ambos transformers causales) |
| Parametros totales | No disponible como modelo propio; los modelos de referencia son 410M (profesor) y 160M (estudiante) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; las evaluaciones usan secuencias de 512 tokens |
| Tipos de cuantizacion | No disponible (tensores de proyeccion almacenados en float32) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | safetensors (`projections.safetensors`, float32) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. El procedimiento consiste en ajustar tres mapas lineales de minimos cuadrados profesor → estudiante entre estados ocultos post-bloque, con indices uno-based: 6 → 3, 12 → 6 y 18 → 9. Cada mapa se obtiene a partir de 65.536 posiciones de calibracion y se evalua sobre 65.536 posiciones de medicion, usando ventanas y URLs distintas extraidas de un unico shard de FineWeb-Edu. La matriz se aplica a la derecha del estado del profesor normalizado por RMS por fila.

Sobre cada mapa se generan 16 pares de factores de perturbacion de rango 8 (`base + sign * scale * (A1 @ B1)`), con la escala calibrada para igualar la norma del residuo base antes de multiplicar por 0.25, 0.5 o 1.0. El resultado medido es la caida de NLL en validacion tras un unico paso SGD solo de features, con longitud L2 normalizada de 0.01 (variante `norm`) o con learning rate constante por capa y lote ajustado para igualar la longitud del paso no perturbado (variante `raw`). Se usan 16 tripletas independientes de lotes de actualizacion, quiz y validacion. La inspiracion metodologica es Command-V (ICLR 2026), adaptada a nivel de token.

## Capacidades

- El repositorio no ofrece capacidades de inferencia: no contiene checkpoint de lenguaje, tokenizer ni pipeline.
- Generacion de texto, razonamiento, codigo, matematicas y vision: no disponibles.
- Tool calling y function calling: no disponibles.
- Soporte de agentes y razonamiento multi-paso: no disponibles.
- Capacidades multilingues: no disponibles; el material esta etiquetado como ingles.
- Capacidad especial: proporciona tensores de proyeccion profesor → estudiante, factores de perturbacion de rango 8 y ficheros de medicion (`summary.json`, `trials.csv`, `run.json`) para reproducir el analisis de alineacion de caracteristicas.

## Casos de uso

- Investigacion sobre destilacion de caracteristicas: usar los tensores `projections.safetensors` como linea base reproducible para comparar predictores de utilidad de actualizaciones en destilacion profesor → estudiante.
- Validacion de metricas de alineacion: emplear los 4.608 ensayos perturbados y las 48 filas base para comprobar si una metrica propuesta (NMSE en features, coseno de gradiente) predice la caida de NLL en un par de modelos Pythia concreto.
- Diseno de experimentos de destilacion de un paso: reproducir el protocolo de paso SGD de longitud L2 fija (0.01) y tripletas de lotes separados para evitar fuga de informacion entre quiz y validacion.
- Analisis de sensibilidad a la direccion de la actualizacion: estudiar la asimetria entre signos opuestos (diferencia media absoluta de 274,65 micro-nats por token con normas iguales) para entender cuanto depende la utilidad de la orientacion del paso.
- Calibracion de proyecciones lineales entre capas: reutilizar el ajuste de minimos cuadrados 6 → 3, 12 → 6 y 18 → 9 como referencia al disenar adaptadores lineales entre modelos de distinta profundidad.
- Auditoria metodologica: revisar el codigo y los ficheros de ejecucion para evaluar el diseno estadistico (intervalos bootstrap de 10.000 remuestreos sobre 16 tripletas) antes de adoptar conclusiones sobre metodos de alineacion.

## Benchmarks y rendimiento

No hay benchmarks de modelos de lenguaje (MMLU, HumanEval, GSM8K) en la informacion disponible. Los resultados publicados son correlaciones de Spearman con la utilidad de la actualizacion, con intervalos percentiles al 95 % de 10.000 remuestreos bootstrap de las 16 tripletas:

| Actualizacion | Agrupacion | Feature | Gradient | Diferencia |
|---|---|---:|---:|---:|
| norm | todas las escalas | -0.003 [-0.093, +0.085] | +0.118 [+0.037, +0.191] | +0.121 [-0.001, +0.245] |
| norm | dentro de escala | +0.001 [-0.017, +0.021] | +0.115 [+0.031, +0.197] | +0.114 [+0.033, +0.188] |
| raw | todas las escalas | +0.057 [+0.048, +0.065] | +0.106 [+0.030, +0.183] | +0.049 [-0.025, +0.123] |
| raw | dentro de escala | +0.008 [-0.010, +0.029] | +0.117 [+0.033, +0.198] | +0.109 [+0.030, +0.181] |

Metricas adicionales reportadas:

| Metrica | Valor |
|---|---|
| NLL inicial media del estudiante | 3,32263 nats por token |
| NLL inicial media del profesor | 3,11348 nats por token |
| Pares de signos evaluados | 2.304 |
| Brecha maxima de NMSE de calibracion | 7,99e-10 |
| Brecha media absoluta de NMSE en hold-out | 0,000271 |
| Diferencia media absoluta de utilidad entre signos opuestos | 274,65 micro-nats por token |
| Cambio medio de utilidad frente a la proyeccion sin perturbar | +3,17 micro-nats por token |
| Acierto de eleccion de signo por coseno de quiz | 53,4 % |
| Acierto de eleccion de signo por alineacion | 48,6 % |

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio no contiene pesos de modelo.
- Para reproducir el estudio completo se necesitan los checkpoints Pythia 410M (profesor) y Pythia 160M (estudiante), ambos de EleutherAI, que caben en una GPU consumer de 8 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el par de modelos; el ajuste de proyecciones sobre 65.536 posiciones de 512 tokens requiere memoria adicional para activaciones, por lo que se recomienda una GPU de 24 GB o superior (RTX 3090/4090, A10, L4) o ejecucion por lotes.
- Despliegue: no hay servidor de inferencia; el material se consume con PyTorch y `safetensors`. No procede vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo desplegable y no se han identificado alternativas equivalentes en la informacion proporcionada. Como referencia del andamiaje experimental, los unicos modelos implicados son Pythia 410M y Pythia 160M de EleutherAI, ambos bajo licencia Apache 2.0 y disponibles en Hugging Face.

## Limitaciones y advertencias

- No es un modelo: no debe descargarse esperando pesos, tokenizer ni capacidad de generacion de texto.
- Los 4.608 ensayos perturbados comparten datos, direcciones y pesos de modelo; son mediciones repetidas emparejadas, no replicaciones independientes.
- Las 48 filas base usan la direccion 0, por lo que no constituyen un grupo de control independiente.
- Los intervalos de confianza condicionan en el par de modelos y en las direcciones elegidas, y solo reflejan variacion de muestreo de lotes; no implican generalizacion entre semillas, dominios ni horizontes de entrenamiento.
- La muestra de datos es pequena y esta restringida al comienzo de un unico shard de FineWeb-Edu, lo que limita la validez externa.
- La diferencia absoluta no nula entre signos opuestos no es por si sola un test de significacion.
- Los resultados caracterizan perturbaciones locales de una proyeccion de minimos cuadrados; no prueban el comportamiento de un adaptador entrenado ni de un entrenamiento prolongado.
- La eleccion de signo emparejada es un diagnostico secundario anadido durante la ejecucion, no una hipotesis pre-registrada.
- Licencia no disponible: no puede asumirse uso comercial sin consultar al autor.
- El almacenamiento de factores redondea a float32 tras el escalado, por lo que se esperan diferencias numericas menores al reconstruir las direcciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/LJYAI/teacher-alignment
- Ficheros de la ejecucion: https://huggingface.co/LJYAI/teacher-alignment/tree/main/runs/vast-teacher-alignment-p1-66601544/20261218-2001_phase1
- Resumen: https://huggingface.co/LJYAI/teacher-alignment/blob/main/runs/vast-teacher-alignment-p1-66601544/20261218-2001_phase1/summary.json
- Ensayos: https://huggingface.co/LJYAI/teacher-alignment/blob/main/runs/vast-teacher-alignment-p1-66601544/20261218-2001_phase1/trials.csv
- Configuracion de la ejecucion: https://huggingface.co/LJYAI/teacher-alignment/blob/main/runs/vast-teacher-alignment-p1-66601544/20261218-2001_phase1/run.json
- Tensores de proyeccion: https://huggingface.co/LJYAI/teacher-alignment/blob/main/runs/vast-teacher-alignment-p1-66601544/20261218-2001_phase1/projections.safetensors
- Grafico de diagnosticos: https://huggingface.co/LJYAI/teacher-alignment/resolve/main/runs/vast-teacher-alignment-p1-66601544/20261218-2001_phase1/diagnostics.png
- Pythia 410M (profesor): https://huggingface.co/EleutherAI/pythia-410m/tree/b012a9e9f9f1da2856656638b545c2a443227022
- Pythia 160M (estudiante): https://huggingface.co/EleutherAI/pythia-160m/tree/bb9bd9573b772c899bda5206af551645138ceed8
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Paper Command-V (ICLR 2026): https://proceedings.iclr.cc/paper_files/paper/2026/hash/b5dd2fb3542ebe92d448aaa93cf73d23-Abstract-Conference.html
