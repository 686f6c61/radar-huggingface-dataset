# dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-nophi-pm2-pmx16-sr2-fob

## Resumen

semsimula-ladder-live-code-d384-l2-none-norc-nophi-pm2-pmx16-sr2-fob es un modelo de lenguaje de investigacion desarrollado por dimitarpg13 dentro del proyecto semsimula, un programa experimental que explora modelos de lenguaje conservativos basados en potencial escalar y mecanica lagrangiana en lugar de la arquitectura transformer. Este modelo concreto es la variante "sin fuerza de par" (no-pair-force) del brazo FO-b-PM2-CODE de la generacion 3 del estudio, entrenada sobre codigo Python del dataset CodeParrot clean.

El modelo tiene 76.435.083 parametros y una arquitectura no-transformer y sin atencion, con inferencia de memoria constante. Su interes principal es metodologico: forma parte de un estudio de ablacion pre-registrado ("ladder study") en el que se comparan recetas de fuerza de par (routed, mixture y ninguna) con datos, horario, lotes y semilla emparejados. El resultado declarado es que la fuerza de par enrutada aporta un 1,0% de mejora en perplejidad sobre esta variante, mientras que la mezcla no aporta nada.

Se trata de un modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin uso comercial previsto y con un unico seed por modelo, lo que limita la resolucion estadistica de sus conclusiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer, sin atencion; modelo de lenguaje conservativo de primer orden con dos pozos de modo Poisson (FO-b-PM2), potencial gaussiano anisotropo, integrador BAOAB y geometria riemanniana (metrica de Jacobi) |
| Parametros totales | 76.435.083 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (evaluado a block 512) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria pytorch); tamano del repo 0,3 GB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia semsimula de "conservative language models": en lugar de la autoatencion del transformer, utiliza un potencial escalar con dinamica lagrangiana, integrada mediante el esquema BAOAB sobre una metrica de Jacobi (geodesicas riemannianas). La variante FO-b-PM2 incorpora dos pozos de modo Poisson ("Poisson-mode registers") y un potencial gaussiano anisotropo. Esta version concreta elimina la fuerza de par: no tiene Vφ, ni score head, ni escala por capa, lo que reduce el recuento en 137.803 parametros respecto a FO-b-PM2-CODE. La inferencia es de memoria constante gracias a la ausencia de atencion.

El entrenamiento se realizo sobre Python de CodeParrot clean, con exactamente 315.392.000 tokens (19.250 pasos x 32 x 512), usando el horario WSD de la escalera durante 16.250 pasos y 3.000 pasos adicionales al learning rate minimo, en una sola sesion de 4,0 horas en una A100 de 80 GB de Colab. El modelo arranca desde el paso 0 con semilla 0 sobre los mismos lotes que la variante routed, de modo que las evaluaciones de las tres variantes estan emparejadas en cada paso. La norma del gradiente supero 1,0 en 86 de 385 pasos registrados, 78 de ellos en los primeros 5.000 pasos.

## Capacidades

- Generacion de texto autoregresiva en ingles, orientada especificamente a codigo Python.
- Modelado de lenguaje sobre codigo: el pipeline declarado es text-generation y la metrica principal es perplejidad sobre CodeParrot clean (validacion).
- Inferencia con memoria constante, al no emplear mecanismo de atencion.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni de razonamiento multi-paso.
- No se declara modo de pensamiento (thinking mode), vision ni audio.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Investigacion en arquitecturas alternativas al transformer: el modelo sirve como punto de referencia reproducible para estudiar modelos conservativos sin atencion, con datos, horario y semilla documentados, y permite comparar directamente contra las variantes routed y mixture del mismo estudio.
- Ablacion controlada de mecanismos: al estar emparejado paso a paso con FO-b-PM2-CODE y FO-b-PM2-CODE-mix, permite medir el efecto aislado de la fuerza de par en un mismo presupuesto de tokens (315.392.000) sin ruido de evaluacion.
- Estudio de eficiencia de memoria en inferencia: su naturaleza sin atencion y de memoria constante lo hace adecuado para experimentos sobre coste de memoria en secuencias largas, aunque la longitud de contexto soportada no esta documentada.
- Generacion de codigo Python en entornos de investigacion: puede emplearse para completar o generar fragmentos de codigo en experimentos academicos, con la cautela de que su perplejidad (5,68) es un 14,48% peor que la de un GPT-2 emparejado (4,96).
- Banco de pruebas para metodos de integracion y fisica computacional aplicada a modelos de lenguaje: el uso de BAOAB, metricas de Jacobi y potenciales gaussianos anisotropos permite validar implementaciones de dinamica lagrangiana en PyTorch.
- Reproduccion de estudios pre-registrados: las predicciones CN1, CN2, CX2 y CX3 estan documentadas con resultado (HIT/MISS), lo que permite replicar el protocolo de evaluacion y contrastar las conclusiones del autor.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| Perplejidad de validacion (CodeParrot clean, split validation, block 512, asentada) | 5,6783 |

La perplejidad asentada es la media de las tres ultimas evaluaciones cada 500 pasos a block 512 (5,58, 5,69 y 5,77, en los pasos 18.000, 18.500 y 19.000). El mejor valor fue 5,58 en el paso 18.000.

Comparativa declarada por el autor en la model card:

| Modelo | Fuerza de par | Parametros | PPL asentada | Diferencia frente a este modelo |
|---|---|---:|---:|---:|
| Este modelo | ninguna | 76.435.083 | 5,68 | - |
| FO-b-PM2-CODE | routed: 16 tokens anteriores elegidos por un score head | 76.572.886 | 5,62 | +1,02% |
| FO-b-PM2-CODE-mix | mezcla sobre todos los tokens anteriores | 76.586.366 | 5,69 | -0,24% |
| GPT-2 emparejado (no en el Hub) | transformer, L = 8 | no disponible | 4,96 | +14,48% |

Resultados de las predicciones pre-registradas: CN1 HIT (5,678, 1,0% por encima de 5,62), CN2 HIT (por debajo de 5,79), CX2 MISS (la mezcla asienta en 5,692, 0,24% por encima de este modelo) y CX3 MISS (ganancia recuperada de -0,24 frente a las tres cuartas partes exigidas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el pico registrado durante el entrenamiento fue de 15,6 GB en una A100 de 80 GB.
- GPU recomendadas: el entrenamiento se ejecuto en una A100 de 80 GB de Colab; no se documentan pruebas en otras GPU.
- Cabe en GPU de consumo: no disponible (no se han publicado mediciones en RTX 4090 u otras GPU de consumo).
- Opciones de despliegue: no disponible; el modelo se distribuye en PyTorch y no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 0,72 s por paso de entrenamiento sobre 346 intervalos registrados de 50 pasos sin evaluacion, en A100 de 80 GB. No se documenta latencia de inferencia.
- Memoria de inferencia: constante por diseno (sin atencion), aunque no se publica el valor concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (CodeParrot clean) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (FO-b-PM2-CODE-NP) | 76.435.083 | no disponible | 5,68 | CC-BY-4.0 | Hugging Face |
| FO-b-PM2-CODE | 76.572.886 | no disponible | 5,62 | no disponible | Hugging Face |
| FO-b-PM2-CODE-mix | 76.586.366 | no disponible | 5,69 | no disponible | Hugging Face |
| GPT-2 emparejado (L = 8) | no disponible | no disponible | 4,96 | no disponible | No en el Hub |

No se dispone de comparativas con modelos publicos de proposito general del mismo tamano (por ejemplo, GPT-2 124M o modelos de ~70-80M parametros) en la informacion proporcionada.

## Limitaciones y advertencias

- Un solo seed por modelo: el emparejamiento elimina el ruido de evaluacion, pero no la dispersion entre semillas de entrenamiento, que no se ha medido. La ganancia del 1,0% de la fuerza de par routed esta en el limite de lo que resuelve un unico seed, y la diferencia del 0,24% de la mezcla queda dentro de ese margen.
- Rendimiento inferior a un transformer emparejado: la perplejidad es un 14,48% peor que la del GPT-2 de referencia (5,68 frente a 4,96).
- Solo ingles y solo codigo Python: el entrenamiento se realizo exclusivamente sobre CodeParrot clean; no hay evidencia de capacidades en otros idiomas ni en texto general.
- Modelo de investigacion sin uso en produccion: 0 descargas y 0 likes; no se documentan cuantizaciones, formatos GGUF ni integracion con servidores de inferencia.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un modelo de ~76M de parametros entrenado en un dominio estrecho, no debe esperarse fiabilidad en generacion abierta.
- Longitud de contexto no documentada: las evaluaciones se realizan a block 512, pero no se especifica el maximo soportado.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el autor no declara garantias ni soporte.
- Metricas no verificadas: el unico resultado de benchmark esta marcado como `verified: false` en el model-index.
- Eliminacion deliberada de componentes: esta variante carece de Vφ, score head y escala por capa, lo que la hace menos capaz que sus hermanas routed y mixture en el mismo presupuesto de tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-nophi-pm2-pmx16-sr2-fob
- Variante routed (FO-b-PM2-CODE): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob
- Variante mixture (FO-b-PM2-CODE-mix): https://huggingface.co/dimitarpg13/semsimula-ladder-live-code-d384-l2-none-norc-pm2-pmx16-sr2-fob-vfmix
- Coleccion "Semantic simulation gen 3 mean-field pair force": https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-mean-field-pair-force-6b27f6814f572e3dc39e9e0e
- Nota de acompanamiento del estudio (repositorio): https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/mean_field/The_Mixture_Pair_Force_Arm.md
- Dataset de entrenamiento: https://huggingface.co/datasets/codeparrot/codeparrot-clean-train
- Dataset de validacion: https://huggingface.co/datasets/codeparrot/codeparrot-clean-valid
