# dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2-2b

## Resumen

L8-PMX-K16-NP-2B es un modelo de lenguaje experimental de 2B tokens de presupuesto de entrenamiento desarrollado por el usuario dimitarpg13 dentro del proyecto semsimula. Se trata de un "conservative language model" de arquitectura no transformer, sin bloques de atencion, que modela la generacion de texto mediante mecanica lagrangiana y un potencial escalar con pozos de modos de Poisson (Poisson-mode wells) integrados exactamente en un flujo amortiguado. El modelo parte de SR2-NP-L8-2B (la variante conservativa de ocho capas sin fuerza de pares) y le anade dieciseis pozos de modos de Poisson, manteniendo datos, lotes, ventanas de evaluacion, tasa de aprendizaje y semilla identicos para permitir una comparacion emparejada paso a paso.

El modelo es relevante como pieza de un estudio de ablacion de mecanismos pre-registrado (ladder study) sobre OpenWebText: no es un modelo de produccion, sino un experimento controlado para medir si los pozos mejoran la perplejidad frente a su gemelo sin ellos. El entrenamiento se detuvo en la pantalla de seleccion del paso 25.000 porque los pozos quedaron por detras de SR2-NP-L8-2B (valor de pantalla Lambda = -0,0148 nats, aproximadamente un 1,5% peor en perplejidad). Aun asi, el modelo depende fuertemente de los pozos: desactivarlos empeora la perplejidad un +47% en el paso 25.000 y un +73% en el paso 30.000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No transformer, sin bloque de atencion; modelo de lenguaje conservativo (energy-based) con potencial escalar anisotropo gaussiano, pozos de modos de Poisson (K=16) e integrador exacto BAOAB/CFC en espacio de Fock |
| Parametros totales | no disponible (el repo ocupa 0,6 GB; el nombre indica 2B tokens de presupuesto, no parametros) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (las evaluaciones usan bloques de 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | no disponible (libreria pytorch; el repo ocupa 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es un "conservative language model" de ocho capas (L8) que sustituye el bloque de atencion por una dinamica lagrangiana con un potencial escalar. La variante PMX-K16 anade dieciseis pozos de modos de Poisson (Poisson-mode registers) integrados de forma exacta en el flujo amortiguado mediante el integrador BAOAB/CFC, con un potencial gaussiano anisotropo y geometria riemanniana (geodesicas de Riemann, metrica de Jacobi). No hay fuerza de pares (NP, no-pair-force) y el modelo esta "screened" (cribado) en profundidad. La arquitectura pertenece a la generacion 3 del proyecto semsimula y se describe como "fully-conservative".

El entrenamiento se realizo sobre Skylion007/openwebtext con un presupuesto de 2,13B tokens y una semilla y configuracion identicas a las de SR2-NP-L8-2B, de modo que ambas ejecuciones se comparan emparejadas por paso. La ejecucion se detuvo justo despues del paso 30.600 (0,50B de 2,13B tokens), en el pico de la tasa de aprendizaje, tras fallar la pantalla pre-registrada del paso 25.000: el criterio exigia una ventaja media Lambda >= 0,0165 nats sobre SR2-NP-L8-2B y se obtuvo Lambda = -0,0148 nats (error estandar 0,0013). Las metricas registradas son perplejidad en validacion sobre bloques de 512 tokens.

## Capacidades

- Generacion de texto en ingles (pipeline text-generation).
- Modelado de lenguaje autoregresivo con evaluacion por perplejidad.
- Razonamiento, codigo, matematicas, vision, audio: no disponible; no hay evidencia en la model card de que el modelo haya sido entrenado o evaluado para estas tareas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles; no hay datos de otros idiomas.
- Capacidad especial: mecanismo de pozos de modos de Poisson con ocupaciones phi_v(t) que modulan la profundidad de cada pozo por posicion; se puede desactivar o congelar en inferencia para estudiar su contribucion.

## Casos de uso

- Estudio de ablacion de mecanismos en investigacion: el modelo permite medir el efecto de anadir pozos de Poisson a una arquitectura conservativa sin atencion, comparando perplejidad emparejada por paso con SR2-NP-L8-2B sobre las mismas ventanas de validacion.
- Analisis de interpretabilidad de modelos energy-based: las variantes "off", "frozen" y "frozen from 128" de las ocupaciones permiten cuantificar cuanto de la prediccion se enruta a traves de los pozos y como cambia con el entrenamiento (+47% y +73% de perplejidad al desactivarlos).
- Validacion de integradores y formulaciones fisicas: sirve como banco de pruebas para integradores exactos (BAOAB/CFC), potenciales gaussianos anisotropos y geometria riemanniana en modelos de lenguaje.
- Reproduccion de experimentos pre-registrados: la configuracion de datos, lotes, semilla y ventanas de evaluacion esta fijada y documentada, lo que permite replicar la pantalla del paso 25.000 y el criterio de parada.
- Comparacion con referencias GPT-2: la coleccion de 2B tokens del proyecto incluye referencias GPT-2 para contextualizar la perplejidad de la arquitectura conservativa frente a transformers clasicos.
- Docencia y divulgacion sobre modelos no transformer: el modelo ilustra una alternativa a la atencion basada en mecanica lagrangiana, con codigo de evaluacion disponible (pm_static_landscape.py).

## Benchmarks y rendimiento

Perplejidad de validacion en bloque 512 sobre el archivo de validacion de la escalera, evaluaciones unicas en los mismos pasos (SR2-NP-L8-2B frente a este modelo):

| Paso | Fase | SR2-NP-L8-2B | Este modelo | Ventaja (nats) |
| ---: | --- | ---: | ---: | ---: |
| 500 | warmup | 919,55 | 918,83 | +0,0008 |
| 1.500 | warmup | 318,06 | 309,61 | +0,0269 |
| 3.000 | warmup | 172,98 | 162,83 | +0,0605 |
| 6.500 | fin de warmup | 100,78 | 100,19 | +0,0058 |
| 8.000 | estable | 85,14 | 85,78 | -0,0076 |
| 12.000 | estable | 71,00 | 71,61 | -0,0086 |
| 16.500 | estable | 63,64 | 63,94 | -0,0047 |
| 20.000 | estable | 59,92 | 60,81 | -0,0147 |
| 25.000 | estable (pantalla) | 57,87 | 58,64 | -0,0134 |
| 30.000 | estable | 55,92 | 56,50 | -0,0103 |
| 30.500 | estable, ultima evaluacion | 55,35 | 56,25 | -0,0161 |

Resumen de la pantalla pre-registrada (ventana de 11 evaluaciones entre los pasos 20.000 y 25.000):

| Pasos | Evaluaciones | Ventaja media (nats) | Dispersion (nats) |
| --- | ---: | ---: | ---: |
| 500 a 3.000 | 6 | +0,0331 | 0,0235 |
| 3.000 a 8.000 | 11 | +0,0231 | 0,0229 |
| 8.000 a 12.000 | 9 | -0,0089 | 0,0020 |
| 12.000 a 16.000 | 9 | -0,0110 | 0,0039 |
| 16.000 a 20.000 | 9 | -0,0081 | 0,0028 |
| 20.000 a 25.000 (pantalla) | 11 | -0,0148 | 0,0041 |
| 25.000 a 30.500 | 12 | -0,0129 | 0,0034 |

Valor de pantalla Lambda = -0,0148 nats (error estandar 0,0013); las once ventajas son negativas (de -0,0093 a -0,0228), por lo que la regla pre-registrada indicaba parar. A 0,53B tokens el mismo modelo habia quedado en 48,55 frente a 49,27 de SR2-NP-L8 (1,46% por debajo). Lectura de pozos desactivados: quitar los pozos cuesta +47% de perplejidad en el paso 25.000 y +73% en el paso 30.000, mientras el gemelo entrenado sin ellos sigue por delante.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,6 GB, lo que sugiere pesos en precision reducida o FP32 de un modelo de escala relativamente pequena, pero no se especifica el numero de parametros ni la precision.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamano del repositorio (0,6 GB) es plausible que quepa en GPU de consumo, pero no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: libreria pytorch; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El codigo de evaluacion esta en el repositorio semsimula-paper (notebooks/conservative_arch/scaleup/debug/pm_static_landscape.py).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (paso 25.000) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L8-PMX-K16-NP-2B (este) | no disponible | no disponible (eval. 512) | 58,64 | CC-BY-4.0 | Hugging Face (dimitarpg13) |
| SR2-NP-L8-2B (gemelo sin pozos) | no disponible | no disponible (eval. 512) | 57,87 | no disponible en esta ficha | Hugging Face (dimitarpg13) |
| L8-PMX-K16-NP (0,53B tokens) | no disponible | no disponible (eval. 512) | 48,55 a 0,53B tokens | no disponible en esta ficha | Hugging Face (dimitarpg13) |
| Referencias GPT-2 del proyecto | no disponible | no disponible | no disponible | no disponible | Coleccion semsimula gen-3 2B |

La comparativa relevante es interna al proyecto semsimula: el gemelo sin pozos SR2-NP-L8-2B y la version del mismo modelo a 0,53B tokens. No se dispone de comparaciones con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo inacabado: la ejecucion se detuvo en la pantalla del paso 25.000 y termino justo despues del paso 30.600 (0,50B de 2,13B tokens), en el pico de la tasa de aprendizaje; las perplejidades son valores de mitad de entrenamiento, no de convergencia.
- No supera a su gemelo: los pozos de Poisson no aportan mejora frente a SR2-NP-L8-2B; a partir del paso 8.000 el modelo queda por detras en perplejidad.
- Dependencia de los pozos: desactivar los pozos degrada la perplejidad un +47% (paso 25.000) y un +73% (paso 30.000), lo que indica que el modelo enruta gran parte de su prediccion a traves de ellos sin ganar con ello.
- Solo ingles y datos OpenWebText: sin cobertura multilingue ni de dominios especializados.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es un modelo de investigacion sin ajuste por RLHF/DPO documentado.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el modelo es experimental y no esta validado para produccion.
- Sin datos de cuantizacion, contexto maximo, parametros exactos ni requisitos de hardware; no apto para despliegue sin evaluacion adicional.
- Las perdidas de este modelo provienen del registro de consola redondeado a cuatro decimales, lo que introduce una precision limitada en las comparaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2-2b
- Gemelo sin pozos SR2-NP-L8-2B: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-sr2-2b
- Version a 0,53B tokens (L8-PMX-K16-NP): https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l8-none-norc-nophi-pm16-pmx16-sr2
- Coleccion 2B tokens (semsimula gen-3): https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-2b-training-tokens-6ad56f3d2a560dd121e59b60
- Nota de pre-registro de la pantalla: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/depth_ladder/L8_PMX_K16_NP_at_2B_and_4B.md
- Script de lectura de pozos: https://github.com/dimitarpg13/semsimula-paper/blob/main/notebooks/conservative_arch/scaleup/debug/pm_static_landscape.py
- Dataset: https://huggingface.co/datasets/Skylion007/openwebtext
