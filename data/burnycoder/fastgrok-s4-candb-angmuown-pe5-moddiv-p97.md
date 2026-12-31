# BurnyCoder/fastgrok-s4-candB-angmuown-pe5-moddiv-p97

## Resumen

`BurnyCoder/fastgrok-s4-candB-angmuown-pe5-moddiv-p97` es un checkpoint experimental de un transformer de juguete entrenado para estudiar grokking (la transición abrupta de memorización a generalización) en la tarea de división modular con módulo 97. Lo publica el autor Libor "Burny" Burian (Hypercurious Lab) como parte del proyecto "Faster Grokking of Modular Addition in Toy Transformers", cuyo objetivo es reducir el coste computacional necesario para reproducir fenómenos de grokking e interpretabilidad mecanística.

El modelo tiene 422.784 parámetros, 2 capas, dimensión de modelo 128 y 4 cabezas de atención, y se entrenó con el método "Mod-Div p=97: CandB AngularMuown (PE5, lr=0.06, wd=0.10, aux=1e-3) + log1p-CE". No está pensado como modelo de propósito general, sino como artefacto reproducible para investigar cómo una red pequeña aprende aritmética modular exacta y qué estructura interna desarrolla al hacerlo.

Su relevancia es metodológica: alcanza accuracy de test del 100 % en 370 pasos (unos 18 segundos de reloj) sobre un conjunto de entrenamiento del 50 %, sin colapsos posteriores al cruce, lo que lo convierte en una referencia útil para comparar variantes de inicialización, regularización y función de pérdida en estudios de interpretabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 2 capas (`power_2l`), `d_model=128`, 4 cabezas de atención, con codificación posicional PE5 |
| Parametros totales | 422.784 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (secuencias cortas de la tarea aritmética; longitud exacta no especificada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica; el modelo procesa secuencias simbólicas de la tarea de aritmética modular |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoint de entrenamiento; el repo ocupa 0.0 GB según la ficha de Hugging Face) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `power_2l`: un transformer encoder-like de 2 capas con `d_model=128` y 4 cabezas de atención, con un esquema de codificación posicional denominado PE5 y una inicialización o parametrización identificada como "AngularMuown". Se entrenó específicamente sobre la tarea `mod_div_power` con módulo 97, fracción de entrenamiento del 50 % y `batch_size=512`, utilizando la pérdida `log1p-CE` (una variante de entropía cruzada con transformación logarítmica). El run forma parte del track `control` de la etapa `stage4`, con semilla 101 y etiqueta completa `S4-02_moddiv_candB_angmuown_pe5_lr0.06_wd0.10_s101`, con hiperparámetros de `lr=0.06`, `wd=0.10` y término auxiliar `aux=1e-3`.

No se detallan en la model card el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de alineación como RLHF o DPO, algo esperable en un experimento de juguete. Los datos reportados indican una generalización muy rápida y estable: `T_train99=310` pasos, `T_first95/T_first99 = 350/370`, y `T_sustained95/T_sustained99 = 350/370`, con un tiempo de reloj hasta el 95 % y 99 % sostenidos de 17,07 s y 18,13 s respectivamente (43,903 ms por paso). No se registraron colapsos posteriores al cruce (0 casos bajo el 95 %) y la accuracy mínima posterior al cruce fue del 99,33 %, terminando en 100,00 % tanto en train como en test.

## Capacidades

- Resolución exacta de división modular en el cuerpo finito Z/97Z para pares de operandos vistos y no vistos en entrenamiento.
- Memorización y generalización de la tabla parcial (50 %) hasta alcanzar el 100 % en el conjunto de test.
- Ejecución de inferencia autoregresiva sobre cadenas del formato `a / b (mod 97) = resultado`.
- Reproducción determinista del experimento mediante la semilla 101 y los hiperparámetros documentados.
- Base para análisis de interpretabilidad mecanística (circuitos, representaciones, Fourier y estructura algorítmica emergente).
- No dispone de capacidades de generación de lenguaje natural, razonamiento abierto, visión, audio, tool calling, agentes ni multilingüismo.

## Casos de uso

- Reproducción de resultados de grokking: sirve para validar el pipeline del proyecto "faster grokking" en una máquina con GPU de consumo, reproduciendo el cruce a 99 % en menos de 20 segundos de reloj.
- Estudio de interpretabilidad mecanística: analizar circuitos y representaciones internas aprendidas por este transformer de 2 capas sobre Z/97Z sin el coste de entrenar modelos más grandes.
- Comparación de variantes de inicialización y regularización: la etiqueta `AngularMuown (PE5, lr=0.06, wd=0.10, aux=1e-3)` permite contrastar frente a otros checkpoints del mismo autor (`candB`, `control`).
- Experimentos de curricula y pérdidas alternativas: usar `log1p-CE` frente a entropía cruzada estándar para medir el efecto sobre `T_train99` y la estabilidad posterior al cruce.
- Validación de técnicas de detección temprana de generalización: monitorizar la caída de pérdida y la emergencia de accuracy en Z/97Z con 50 % de datos etiquetados.
- Material docente para cursos de interpretabilidad o de dinámica de entrenamiento de transformers de juguete: el modelo cabe en CPU/GPU y su comportamiento está completamente documentado en la model card.
- Punto de partida para transferencia: iniciar experimentos con módulos primos distintos o grupos no abelianos más amplios partiendo de esta configuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido habitual (MMLU, HumanEval, GSM8K). La model card sí reporta métricas propias del experimento de grokking:

| Metrica | Valor |
|---|---|
| T_train99 | 310 pasos |
| T_first95 / T_first99 | 350 / 370 pasos |
| T_sustained95 / T_sustained99 | 350 / 370 pasos |
| Wall-clock a 95 % sostenido | 17,07 s |
| Wall-clock a 99 % sostenido | 18,13 s |
| ms por paso | 43,903 ms |
| Colapsos post-cruce (<95 %) | 0 |
| Accuracy minima post-cruce (test) | 99,33 % |
| Accuracy final train / test | 100,00 % / 100,00 % |
| Tiempo hasta 99 % (referencia del proyecto) | 18,13 s |

Ejemplos verificados de la model card (predicción top-1 con probabilidad 1,0000):

| Entrada | Predicción | Ground truth |
|---|---|---|
| `17 / 86 (mod 97)` | 69 | 69 |
| `71 / 75 (mod 97)` | 10 | 10 |
| `67 / 5 (mod 97)` | 91 | 91 |
| `55 / 87 (mod 97)` | 43 | 43 |
| `92 / 33 (mod 97)` | 41 | 41 |
| `32 / 23 (mod 97)` | 52 | 52 |
| `46 / 36 (mod 97)` | 39 | 39 |
| `75 / 65 (mod 97)` | 31 | 31 |

## Requisitos de hardware

- VRAM estimada para inferencia: del orden de megabytes; 422.784 parámetros en fp32 ocupan aproximadamente 1,7 MB, y en fp16 unos 0,85 MB, más overhead de activaciones y framework.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100/H100. Una RTX 4090 o una GPU de consumo de gama media-baja ejecutan holgadamente el modelo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo (incluso con menos de 4 GB de VRAM) y también en CPU.
- Opciones de despliegue: al ser un checkpoint PyTorch y no estar en formatos GGUF, la vía natural es PyTorch directamente o TorchScript/ONNX; vLLM, llama.cpp, Ollama y TGI no están documentados para este modelo y, dado su tamaño, no aportan ventajas.
- Latencia y throughput estimados: el entrenamiento completo se ejecutó a 43,903 ms por paso con `batch_size=512`; no se han publicado cifras específicas de inferencia ni de throughput, por lo que no están disponibles.

## Comparativa con modelos similares

No se dispone de fichas comparables en la información proporcionada, por lo que la comparativa detallada figura como "no disponible". Como referencia cualitativa, el modelo pertenece a la familia de "toy transformers" de interpretabilidad mecanística y aritmética modular, frente a los cuales este checkpoint destaca por la rapidez del cruce (18,13 s para 99 % sostenido) y por la documentación detallada de métricas y estabilidad posterior.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fastgrok-s4-candB-angmuown-pe5-moddiv-p97 | 422.784 | No disponible | 100 % test en Z/97Z a 370 pasos | MIT | Hugging Face y GitHub del proyecto |
| Otras variantes del repositorio "faster grokking" | No disponible | No disponible | No disponible | No disponible | GitHub del proyecto |
| Transformers de juguete para aritmética modular (literatura de grokking) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo de juguete: no es apto para tareas generales de lenguaje, razonamiento abierto ni producción.
- Dominio restringido: solo está demostrado para división modular con módulo 97; el comportamiento fuera de ese dominio no está garantizado ni documentado.
- Riesgo de alucinación: no aplica en el sentido habitual, pero existe riesgo de errores en operandos fuera de la distribución de entrenamiento; la model card no documenta comportamiento en esos casos.
- Sesgos conocidos: no disponibles; el entrenamiento sobre un conjunto sintético de aritmética modular limita la exposición a sesgos sociales, pero no se ha auditado.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones, aunque su utilidad comercial es marginal.
- Caveat de producción: el repo de Hugging Face ocupa 0.0 GB y las descargas y likes son 0; no hay pipeline definido ni documentación sobre requisitos de inferencia o tokenizer. El uso previsto es experimental y de investigación.
- Las métricas de entrenamiento son específicas del run `S4-02` con semilla 101 y pueden no reproducirse sin los demás artefactos del proyecto.

## Enlaces

- [Hugging Face: BurnyCoder/fastgrok-s4-candB-angmuown-pe5-moddiv-p97](https://huggingface.co/BurnyCoder/fastgrok-s4-candB-angmuown-pe5-moddiv-p97)
- [Repositorio del proyecto: faster-grokking-of-modular-addition-in-toy-transformer](https://github.com/BurnyCoder/faster-grokking-of-modular-addition-in-toy-transformer)
