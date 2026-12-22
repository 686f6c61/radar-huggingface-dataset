# BurnyCoder/collider-ml-t1-m2-c3-top-muon-reg-s42

## Resumen

BurnyCoder/collider-ml-t1-m2-c3-top-muon-reg-s42 es un modelo de aprendizaje automatico supervisado, basado en PyTorch, disenado para la clasificacion de jets (jet tagging) en fisica de colisiones de alta energia. Lo desarrolla Libor "Burny" Burian (Hypercurious Lab) dentro de un proyecto de collider physics machine learning, y su objetivo es distinguir jets originados por quarks top de jets de fondo QCD, una tarea clasica de reconstruccion de eventos en experimentos como el LHC.

El modelo cuenta con 2.327.284 parametros y se presenta como Lorentz-equivariant, es decir, su arquitectura respeta las simetrias de Lorentz propias de los datos de fisica de particulas. El identificador interno de la ejecucion (`t1_m2_c3_top_muon_reg_s42`) sugiere el uso de optimizador Muon y regularizacion, con semilla 42. Es un modelo de investigacion pequeno, con muy poca traccion publica (10 descargas, 0 likes), orientado a experimentacion academica mas que a despliegue en produccion.

Su relevancia radica en el nicho: modelos pequenos y equivariantes para clasificacion de jets que logran una precision del 94,3 % y un ROC AUC de 0,987 en el conjunto de evaluacion reportado por el autor, con una calibracion muy buena (ECE de 0,00143). No es un modelo de lenguaje ni un transformer generativo, sino un clasificador especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador Lorentz-equivariante en PyTorch; detalles en el repositorio del autor) |
| Parametros totales | 2.327.284 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion, no generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0.0 GB; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card indica que el modelo es Lorentz-equivariante y esta implementado en PyTorch, pero no detalla la arquitectura concreta (tipo de capas, mecanismo de equivariancia, profundidad o dimensiones ocultas). El codigo y el articulo asociados se encuentran en el repositorio `github.com/BurnyCoder/collider-physics-machine-learning`, que es la fuente principal para conocer los detalles arquitectonicos.

El identificador de la ejecucion (`t1_m2_c3_top_muon_reg_s42`) apunta a un entrenamiento con optimizador Muon, alguna forma de regularizacion y semilla 42, sobre el dataset denominado `top`. No se proporcionan datos sobre el numero de ejemplos de entrenamiento, la composicion del dataset, ni si hubo tecnicas de calibracion posteriores (aunque la metrica ECE se reporta "val temp-scaled", lo que sugiere temperature scaling en validacion).

## Capacidades

- Clasificacion binaria de jets: distingue jets de top frente a jets de QCD.
- Equivariancia de Lorentz: la arquitectura respeta las rotaciones y boosts propios de los datos de colisiones.
- Salida probabilistica calibrada: probabilidades por clase (los ejemplos muestran valores como p=0.9999 o p=0.99858).
- Procesamiento de jets con numero variable de constituyentes (los ejemplos muestran entre 17 y 61 constituyentes).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de jets en analisis de fisica de altas energias: el modelo se aplica a jets reconstruidos (con sus constituyentes, masa, momento transverse) para separar senales de top del fondo QCD, con una precision del 94,3 % y ROC AUC de 0,987 en la evaluacion del autor.
- Etiquetado rapido en pipelines de reconstruccion de eventos: al tener solo 2,3 millones de parametros, puede ejecutarse en CPU o GPU modesta dentro de cadenas de procesamiento de eventos simulados o de datos reales.
- Estudio de calibracion de clasificadores: su ECE de 0,00143 lo hace util como referencia para comparar metodos de calibracion (temperature scaling) en tareas de fisica.
- Investigacion en arquitecturas equivariantes: sirve como punto de partida para reproducir o extender modelos Lorentz-equivariantes en tareas de jet tagging.
- Analisis de sculpting de masa QCD: la metrica DCorr de 0,66440 permite evaluar el sesgo inducido en la distribucion de masa del fondo, relevante para estudios de senal.
- Docencia y prototipado: modelo pequeno y con licencia MIT, adecuado para experimentos academicos de clasificacion de jets sin requerir grandes recursos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Accuracy | 0.94295 |
| ROC AUC / Macro OvO AUC | 0.98730 |
| R50 | 573.61932 |
| R30 | 2347.83721 |
| ECE (val temp-scaled) | 0.00143 |
| QCD Mass-Sculpting DCorr | 0.66440 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 2,3 millones de parametros, el modelo ocupa del orden de decenas de MB en punto flotante de 32 bits (estimacion a partir del numero de parametros; no confirmada en la model card).
- GPU recomendadas: cualquier GPU moderna es sobrada; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada es mas que suficiente.
- Cabe en GPU de consumo y en CPU: si, con amplio margen.
- Opciones de despliegue: no se especifican en la model card; al ser un modelo PyTorch, el despliegue natural es via PyTorch o TorchScript. No hay evidencia de soporte para vLLM, llama.cpp, Ollama o TGI (no aplican a un clasificador de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (clasificadores Lorentz-equivariantes de jet tagging) con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Modelo de investigacion con muy poca validacion externa: 10 descargas y 0 likes; no hay evidencia de uso en produccion ni de replicacion independiente.
- Sesgos conocidos: no disponibles; al entrenarse sobre el dataset `top`, su comportamiento fuera de esa distribucion (otros procesos, otras condiciones del detector) es incierto.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas con alta confianza; los ejemplos muestran probabilidades muy cercanas a 1.
- Limitaciones de contexto o idioma: no aplica (no es un modelo de lenguaje).
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligacion de incluir el aviso de copyright.
- Caveats para produccion: el repositorio tiene un tamano de 0.0 GB, por lo que los pesos pueden no estar disponibles o no haberse subido; la arquitectura y el formato de pesos no se detallan en la model card; el pipeline no esta definido en Hugging Face.
- Las metricas reportadas provienen de una unica fuente (`results/t1_m2_c3_top_muon_reg_s42.json`) y no se han verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/BurnyCoder/collider-ml-t1-m2-c3-top-muon-reg-s42
- Codigo y articulo: https://github.com/BurnyCoder/collider-physics-machine-learning
