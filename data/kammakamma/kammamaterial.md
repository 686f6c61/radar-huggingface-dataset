# kammakamma/KammaMaterial

## Resumen

KammaMaterial (`KAMMA-MAT-01`) es un modelo de clasificación tabular desarrollado por KammaKamma que estima la clase taxonómica de material (tipo espectral) de un asteroide a partir de sus colores fotométricos, albedo y parámetros orbitales. No es un modelo de lenguaje ni una red neuronal profunda: se trata de un clasificador LightGBM entrenado sobre 27 características tabulares que predice entre 8 clases taxonómicas: S, C, PD, M, E, V, A y KL.

El modelo se entrenó con aproximadamente 164.000 asteroides con taxonomía procedente de SsODNet (IMCCE), empleando validación cruzada de 5 particiones y evaluándose únicamente sobre objetos con espectros reales. El problema que resuelve es relevante en ciencia planetaria: la mayoría de asteroides carecen de espectro, pero sí disponen de colores fotométricos y datos orbitales de catálogos como NEOWISE o el JPL Small-Body Database, por lo que un clasificador tabular permite inferir su composición superficial de forma masiva y a bajo coste computacional.

Es relevante ahora por su enfoque práctico: inferencia en CPU, sin dependencias pesadas (numpy, lightgbm y huggingface_hub), pesos en texto plano sin ficheros pickle y licencia permisiva CC BY 4.0 para pesos y MIT para el código. Sus limitaciones están documentadas con transparencia en la propia model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LightGBM (gradient boosting sobre árboles de decisión), clasificación tabular |
| Parámetros totales | no disponible (modelo de árboles; el número de parámetros como "pesos" no aplica) |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (no es un modelo secuencial; recibe un vector de 27 características) |
| Tipos de cuantización | no disponible (no requiere cuantización) |
| Idiomas soportados | inglés (documentación y metadatos; el modelo procesa datos numéricos) |
| Licencia | Pesos y textos: CC BY 4.0; código: MIT |
| Formato de pesos | Ficheros de modelo LightGBM en texto plano (sin pickle), distribuidos vía `huggingface_hub` |

## Arquitectura y entrenamiento

El modelo es un clasificador LightGBM de gradient boosting sobre árboles de decisión, con 27 características de entrada agrupadas en cuatro bloques: colores AB (`u-g`, `g-r`, `r-i`, `i-z`, `c-o` de ATLAS), colores Vega (`Y-J`, `J-H`, `J-K`, `H-K`, `V-R`, `V-I`, `BV`), parámetros de fase y albedo (`G1_V`, `G2_V`, `G1_o`, `G2_o`, `log_pV`, `pIR_pV`) y parámetros orbitales (`a`, `e`, `i`, `q`, `tj`, `H`, `ist_neo_f`, `log_radar_alb`, `sc_oc`). Admite valores ausentes en las características de entrada.

El entrenamiento empleó alrededor de 164.000 asteroides con taxonomía conocida en SsODNet, con validación cruzada de 5 particiones. La evaluación se restringió a objetos con espectros reales: 6.414 asteroides con espectro, donde alcanza un 73,0 % de acierto frente al 42,9 % de la línea base de predecir siempre la clase más frecuente (S). En asteroides cercanos a la Tierra con espectro (1.628 objetos) obtiene un 73,4 % frente al 71,1 % de la línea base. Los datos de origen incluyen SsODNet (IMCCE, Berthier et al. 2023), diámetros y albedos de NEOWISE (NASA/JPL-Caltech) y el JPL Small-Body Database. No se documenta el uso de RLHF ni de técnicas de ajuste por preferencias, al no tratarse de un modelo generativo.

## Capacidades

- Clasificación taxonómica de asteroides en 8 clases de material: S, C, PD, M, E, V, A y KL.
- Entrada de 27 características tabulares con valores ausentes permitidos.
- Predicción probabilística por clase (vector de probabilidades sobre las 8 clases).
- Inferencia en CPU sin GPU y con dependencias mínimas (numpy, lightgbm, huggingface_hub).
- Carga directa desde el repositorio de Hugging Face mediante `snapshot_download` y la función `load` del paquete `kamma_models`.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: no es un modelo de lenguaje.
- No dispone de capacidades de visión, audio ni multilingüismo más allá de los metadatos en inglés.

## Casos de uso

- Clasificación masiva de catálogos sin espectro: aplicar el modelo a los millones de asteroides del JPL Small-Body Database que tienen colores y parámetros orbitales para asignar una clase taxonómica provisional a escala de catálogo.
- Priorización de observaciones telescópicas: usar las probabilidades del modelo para seleccionar qué asteroides conviene observar espectroscópicamente, ordenando por incertidumbre o por rareza de la clase predicha (por ejemplo, candidatos a M o E).
- Estudio de poblaciones por familia dinámica: agrupar asteroides por familia orbital y comparar la distribución de tipos taxonómicos inferidos para caracterizar la composición de cada familia.
- Análisis de asteroides cercanos a la Tierra: aplicar el modelo a objetos NEO con colores y datos radar, siendo consciente de su limitación documentada para distinguir tipos metálicos (M, E, A) en esta población.
- Enriquecimiento de bases de datos astronómicas: integrar el modelo en pipelines de ETL que consumen SsODNet, NEOWISE y JPL y completar el campo de taxonomía con una estimación probabilística y su incertidumbre.
- Reproducibilidad y auditoría científica: ejecutar el modelo en entornos sin GPU y sin ficheros pickle para replicar los resultados publicados y auditar el flujo de clasificación en informes de investigación.
- Docencia y divulgación: ilustrar conceptos de taxonomía de asteroides y de clasificación con aprendizaje automático sobre datos tabulares reales, con un coste computacional mínimo en portátiles.

## Benchmarks y rendimiento

| Conjunto de evaluación | Exactitud | Línea base (clase mayoritaria) |
|---|---|---|
| Asteroides con espectro (6.414 objetos) | 73,0 % | 42,9 % |
| Asteroides cercanos a la Tierra con espectro (1.628 objetos) | 73,4 % | 71,1 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un LLM sino un clasificador tabular.

## Requisitos de hardware

- VRAM: no aplica (inferencia en CPU; el modelo de árboles LightGBM y 27 características de entrada no requieren memoria de GPU).
- GPU recomendadas: no necesaria; funciona en cualquier CPU.
- Cabe en consumer GPU: no aplica, al no requerir GPU.
- Opciones de despliegue: carga directa desde el repositorio de Hugging Face con `snapshot_download` y la función `load` del paquete `kamma_models`; dependencias numpy, lightgbm y huggingface_hub. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI porque no son aplicables a un modelo de árboles.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El repositorio tiene un tamaño de 0,0 GB y los pesos se distribuyen en texto plano, lo que sugiere una huella en disco muy reducida.

## Comparativa con modelos similares

No se han encontrado modelos comparables en la información disponible. No se documentan alternativas de clasificación taxonómica tabular de asteroides con arquitectura LightGBM, ni características de referencia para establecer una comparativa rigurosa en parámetros, contexto, rendimiento y disponibilidad.

| Modelo | Arquitectura | Clases | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|
| KammaMaterial (KAMMA-MAT-01) | LightGBM, 27 características | 8 (S, C, PD, M, E, V, A, KL) | CC BY 4.0 (pesos) / MIT (código) | Hugging Face + GitHub | 73,0 % en 6.414 asteroides con espectro |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Escaso rendimiento en asteroides cercanos a la Tierra: los tipos metálicos M, E y A no se reconocieron en ningún caso (0 de 44, 0 de 9 y 0 de 23 objetos respectivamente).
- Las probabilidades están sesgadas en torno a 10 puntos porcentuales de media, por lo que no deben interpretarse como probabilidades calibradas.
- Usar únicamente parámetros orbitales empeora el resultado frente a predecir siempre la clase S en asteroides cercanos a la Tierra.
- La exactitud global del 73,0 % implica un 27 % de error incluso en la mejor condición evaluada; las predicciones deben tratarse como orientativas y no como sustituto de una espectroscopia.
- Sesgos de muestreo heredados de SsODNet, NEOWISE y JPL: la distribución de clases es muy desigual (la clase mayoritaria es S, con un 42,9 %), lo que penaliza la detección de tipos raros.
- El modelo genera con ayuda declarada de IA (Claude); debe citarse correctamente según la sección de crédito de la model card.
- Licencia CC BY 4.0 para pesos y textos y MIT para código: permite uso comercial con atribución, pero no se ofrece garantía alguna ni se asume responsabilidad sobre usos derivados.
- No es un modelo generativo ni de lenguaje: no admite instrucciones en lenguaje natural, ni razonamiento, ni tool calling.
- Versión 1.0; no consta soporte activo ni mantenimiento posterior en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kammakamma/KammaMaterial
- GitHub del proyecto (todos los modelos KAMMA, tests y listado de exclusiones): https://github.com/KammaKamma/kamma-models
- SsODNet (IMCCE): https://ssp.imcce.fr/webservices/ssodnet/
- NEOWISE (NASA/JPL-Caltech): no se ha proporcionado enlace directo en la información disponible
- JPL Small-Body Database: no se ha proporcionado enlace directo en la información disponible
- Paper: no disponible
- Demo: no disponible
