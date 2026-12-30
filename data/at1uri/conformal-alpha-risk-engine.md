# At1uri/conformal-alpha-risk-engine

## Resumen

Conformal Alpha Risk Engine es un modelo tabular de regresion supervisada publicado por el usuario At1uri en Hugging Face. Su funcion concreta es predecir la semianchura del intervalo de prediccion conforme condicional (`interval_half_width_bps`) asociado a una previsión de alfa sistematico en entornos financieros con heteroscedasticidad, colas pesadas y shocks de regimen. El modelo devuelve ese valor en puntos basicos (bps), de modo que un motor de riesgo puede construir intervalos de cobertura adaptativa sin asumir una distribucion parametrica concreta.

No es un modelo de lenguaje ni un transformer: se trata de un MLP residual con compuerta (`gated_residual_mlp`) de 5.404 parametros, implementado en NumPy puro y distribuido en formato `safetensors`. La entrada es un vector de 8 dimensiones y la salida es un unico escalar. Su relevancia practica esta en que ofrece inferencia conforme adaptativa con muy poco coste computacional, apta para pipelines de gestion de riesgo institucional donde el ajuste dinamico de anchuras de intervalo ante cambios de volatilidad es critico.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, fue creado el 30 de diciembre de 2026 y su tamano es de 0,0 GB. No se ha publicado pipeline ni idiomas asociados a la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gated_residual_mlp` (MLP residual con compuerta sigmoide y conexion skip lineal) |
| Parametros totales | 5.404 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo tabular, no secuencial) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `safetensors` |
| Dimension de entrada | 8 |
| Dimension oculta | 64 |
| Dimension de salida | 1 |
| Restriccion de seguridad | Semianchura minima recortada a `>= 5.0 bps` |
| Libreria / dependencias | NumPy puro + `safetensors` |
| Repositorio de benchmarks | `At1uri/conformal-alpha-benchmarks` |

## Arquitectura y entrenamiento

La arquitectura declarada es `gated_residual_mlp`, con `input_dim=8`, `hidden_dim=64` y `output_dim=1`. Incorpora una conexion skip lineal y una compuerta residual sigmoide, un patron habitual en modelos tabulares que permite modular la contribucion de la rama no lineal segun el regimen de la entrada. La salida se interpreta como la semianchura del intervalo de prediccion conforme condicional en bps, y se aplica un recorte inferior de 5,0 bps como restriccion de seguridad para evitar intervalos degenerados.

El artefacto incluye `model.safetensors`, `config.json`, `conformal_risk_model.py` e `inference.py`. La model card indica que el entrenamiento alcanzo su mejor MSE de validacion normalizado en la epoca 220, con un valor de 0,000076. No se detallan el volumen de tokens o muestras de entrenamiento, la composicion exacta del dataset ni si hubo etapas de aprendizaje por refuerzo o ajuste preferencial; al tratarse de un modelo de regresion tabular, esos elementos no aplican del mismo modo y se reportan como no disponibles.

## Capacidades

- Prediccion de semianchura de intervalos de prediccion conformes a partir de un vector de 8 caracteristicas tabulares.
- Inferencia libre de distribucion (distribution-free) para construir intervalos con cobertura adaptativa en predicciones de alfa.
- Adaptacion al regimen: la model card reporta una separacion del 100 % en la ampliacion de intervalos entre regimenes de shock y de calma.
- Inferencia en NumPy puro, sin dependencias de frameworks de deep learning, facilitando el despliegue en entornos restringidos.
- Restriccion operativa de semianchura minima de 5,0 bps aplicada en la salida.
- Salida escalar en puntos basicos, directamente consumible por motores de riesgo y dimensionamiento de posiciones.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision ni audio; no es un modelo generativo.

## Casos de uso

- Dimensionamiento de posiciones con conciencia de riesgo: el modelo predice una semianchura en bps para cada previsión de alfa generada por un motor cuantitativo, de forma que la exposicion se escala en funcion de la incertidumbre estimada y no solo del retorno esperado.
- Gestion de riesgo en tiempo casi real: dado que la inferencia corre en NumPy puro sobre un MLP de 5.404 parametros, puede evaluarse por cada previsión y por cada simbolo sin coste apreciable de latencia.
- Deteccion de regimenes de volatilidad: la ampliacion reportada del 100 % entre regimenes de shock y de calma permite usar la semianchura como senal auxiliar para activar limites de riesgo o reducir apalancamiento.
- Backtesting de estrategias de alfa: en lugar de fijar anchuras constantes, la semianchura predicha permite construir bandas adaptativas y evaluar la cobertura empirica de los intervalos fuera de muestra.
- Ajuste de intervalos conformes en produccion: el modelo puede actuar como capa final del pipeline de conformal prediction, sustituyendo reglas heuristicas por una funcion aprendida condicionada a 8 variables de contexto.
- Investigacion academica sobre conformal prediction adaptativa: como referencia reproducible y ligera para comparar metodos de conformal adaptativo bajo colas pesadas.
- Monitorizacion de cambios de regimen en carteras multi-activo: la semianchura agregada por activo actua como indicador de estres, comparable con un indice de volatilidad implicita o un VIX interno.
- Integracion en sistemas de alertas: umbrales sobre la semianchura predicha pueden disparar alertas operativas cuando un activo pasa de regimen calmo a regimen de shock.

## Benchmarks y rendimiento

Los datos siguientes proceden del `model-index` de la model card del autor, con `n = 2.000` observaciones fuera de muestra y sobre el dataset `At1uri/conformal-alpha-benchmarks`. Todos los resultados estan marcados como `verified: false`.

| Metrica | Valor | Notas |
|---|---:|---|
| OOS Pearson IC | 1,0000 | Correlacion fuera de muestra entre semianchura predicha y la referencia |
| OOS MSE (bps²) | 1,8904 | Error cuadratico medio fuera de muestra |
| OOS MAE (bps) | 1,0022 | Error absoluto medio fuera de muestra |
| Shock Widening Separation | 100,00 % | Porcentaje de casos con `shock > calm median` |
| Best Validation MSE (normalizado, epoca 220) | 0,000076 | Mejor validacion durante entrenamiento |

Un Pearson IC de 1,0000 junto con un MAE de 1,0022 bps es un resultado poco habitual y debe interpretarse con cautela; no hay benchmark externo ni comparacion con modelos de terceros en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 MB en la practica, dado que el modelo tiene 5.404 parametros (del orden de decenas de kilobytes en `float32`). Corre sin dificultad en CPU.
- GPU recomendadas: no se requieren GPU. Cualquier CPU moderna, Raspberry Pi o entorno contenedorizado puede servirlo. GPU opcional, sin beneficio medible frente a CPU para este tamano.
- Cabe en GPU consumer y en entornos sin GPU, incluidos dispositivos de borde.
- Opciones de despliegue: ejecucion directa con `inference.py` y `conformal_risk_model.py` sobre NumPy; carga de pesos con `safetensors`. No se han publicado conversiones a GGUF, ni integracion con vLLM, llama.cpp, Ollama o TGI (no son aplicables a un modelo tabular de este tipo).
- Latencia y throughput: no disponibles como cifras publicadas. Dado el tamano, la latencia por llamada en CPU sera del orden de microsegundos a pocos milisegundos.

## Comparativa con modelos similares

No se han encontrado modelos publicos directamente comparables en el repositorio ni en la model card, que solo enlaza artefactos del mismo autor (un Studio interactivo, un dataset de benchmarks y un vault de investigacion). No hay informacion de alternativas de terceros en la documentacion proporcionada.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Conformal Alpha Risk Engine (At1uri) | 5.404 | no aplica (tabular) | Prediccion de semianchura conforme condicional | MIT | Hugging Face, safetensors |
| Alternativas de terceros | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de regresion tabular de 5.404 parametros; no es un modelo de lenguaje y no debe esperarse capacidad generativa, de razonamiento o de codigo.
- Sin informacion publicada sobre sesgos en los datos de entrenamiento. Al tratarse de datos financieros, existe riesgo de sesgo hacia el universo de activos y el periodo historico utilizados para construir el dataset de benchmarks.
- Riesgo de sobreajuste y de sobrevaloracion de resultados: el Pearson IC de 1,0000 en fuera de muestra con solo 2.000 observaciones y el `verified: false` de las metricas sugieren que el autor no ha publicado validacion independiente. Debe validarse en registros propios antes de usar en produccion.
- Cobertura limitada del dominio: entrenado para predicciones de alfa en puntos basicos; extrapolar a otros dominios o a intervalos de otras magnitudes no esta soportado.
- Restriccion de semianchura minima de 5,0 bps impuesta por disenno; en activos cuyo ruido natural es inferior a ese umbral, los intervalos quedaran sobrecubiertos.
- No se han publicado detalles de robustez ante deriva de datos, cambios regulatorios o discontinuidades en la fuente de las 8 caracteristicas de entrada.
- Licencia MIT, sin restricciones para uso comercial.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de terceros; tratar como investigacion experimental y no como modelo de produccion consolidado.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/At1uri/conformal-alpha-risk-engine
- Dataset de benchmarks: https://huggingface.co/datasets/At1uri/conformal-alpha-benchmarks
- Studio interactivo: https://huggingface.co/spaces/At1uri/conformal-alpha-interval-studio
- Vault de investigacion: https://huggingface.co/At1uri/quant-conformal-alpha-vault
- Paper, blog o demo adicionales: no disponibles.
