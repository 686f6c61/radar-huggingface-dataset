# akashiitkanpur/indian-legal-lm-58m-rhetorical-roles

## Resumen

Indian Legal LM 58M: Rhetorical Role Labelling es un modelo de clasificacion de texto desarrollado por akashiitkanpur (IIT Kanpur, asignatura CS781) que etiqueta cada frase de una sentencia judicial india con su rol retorico entre 13 categorias posibles (Fact, Issue, ArgumentPetitioner, ArgumentRespondent, Statute, Dissent, PrecedentReliedUpon, PrecedentNotReliedUpon, PrecedentOverruled, RulingByLowerCourt, RatioOfTheDecision, RulingByPresentCourt y None). Se trata de un ajuste fino del modelo base akashiitkanpur/indian-legal-lm-58m mediante LoRMA+ y una cabeza de clasificacion por frase.

El modelo tiene 58,7 millones de parametros (0,38 millones corresponden a los adaptadores LoRMA+ fusionados en los pesos) y una arquitectura transformer de 10 capas con atencion bidireccional sobre el contexto de cada frase (48 tokens previos, la frase hasta 128 tokens y 48 tokens siguientes). Su relevancia radica en que aborda una tarea especifica de procesamiento de lenguaje juridico indio, un dominio con pocos recursos abiertos, y lo hace con un modelo pequeno que puede ejecutarse en hardware muy modesto (se entreno en una Tesla T4 en unos 9 minutos).

El rendimiento no es alto: Macro-F1 de 0,4460 en el conjunto de test oficial (puesto 98 de 129) y 0,436 en desarrollo. Es un modelo de investigacion y docencia, no una herramienta lista para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 10 capas (RMSNorm, RoPE, SwiGLU, atencion multi-cabeza, 576 dimension oculta) con atencion bidireccional y cabeza de clasificacion lineal |
| Parametros totales | 58.712.845 (58,7 M); 0,38 M de adaptadores LoRMA+ fusionados |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Por frase: hasta 128 tokens de la frase objetivo mas 48 tokens de la frase anterior y 48 de la siguiente; embedding de posicion relativa con 10 buckets |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | other (sin licencia open source elegida; requiere permiso del autor para usos mas alla de investigacion y docencia o redistribucion) |
| Formato de pesos | safetensors (tamano del repo: 0,2 GB) |

## Arquitectura y entrenamiento

El modelo parte del backbone indian-legal-lm-58m, un transformer de 10 capas con 576 dimensiones ocultas, RMSNorm, RoPE, SwiGLU y atencion multi-cabeza. La innovacion clave es que la atencion es bidireccional (cada token ve todo el input), lo que exige `trust_remote_code=True` y explica el tag `custom_code`. Cada frase se procesa en contexto: se concatena el final de la frase anterior (48 tokens), la frase objetivo (hasta 128 tokens) y el inicio de la frase siguiente (48 tokens); solo se hace mean-pooling de los tokens de la frase objetivo. A esa representacion se le suma un embedding aprendido de la posicion relativa de la frase en el documento (10 buckets de inicio a fin) y una cabeza lineal produce una de las 13 etiquetas.

El entrenamiento uso el conjunto de la competicion CS781 (fase 3, Rhetorical Roles) con sentencias de dos dominios, Corporate Law e IT, entrenados conjuntamente; el split oficial de desarrollo se uso para seleccion de modelo. Se aplico LoRMA+ (adaptacion low-rank multiplicativa, `W = (I + s·B·A)·W0`) con rango 8 y alfa 16 sobre las proyecciones de atencion, manteniendo congelado el backbone y entrenando completamente la cabeza y el embedding de posicion. La perdida fue entropia cruzada con pesos de clase proporcionales a 1/raiz(cuenta). Optimizador AdamW con learning rate 5e-4 para adaptadores y 1e-3 para la cabeza, weight decay 0,01, 6% de warmup y gradient clipping 1,0. Early stopping sobre Macro-F1 de desarrollo (paciencia 3); se ejecutaron 5 epocas y el checkpoint publicado es el de la epoca 2. Se entreno en una Colab Tesla T4 con precision mixta en unos 9 minutos.

## Capacidades

- Clasificacion de frases de sentencias judiciales indias en 13 roles retoricos (Fact, Issue, ArgumentPetitioner, ArgumentRespondent, Statute, Dissent, PrecedentReliedUpon, PrecedentNotReliedUpon, PrecedentOverruled, RulingByLowerCourt, RatioOfTheDecision, RulingByPresentCourt, None).
- Procesamiento de documentos completos: `model.predict` acepta una lista de frases en orden o una lista de documentos; el modelo usa las frases vecinas y la posicion relativa en el documento.
- Salida de probabilidades por rol con `return_probs=True`.
- Capacidad de extraccion de caracteristicas (feature-extraction) y clasificacion de texto (text-classification) segun los tags del Hub.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni razonamiento multi-paso.
- Multilingue: no; solo ingles.

## Casos de uso

- Segmentacion estructural de sentencias para investigacion juridica: dado un fallo completo dividido en frases, el modelo asigna roles para localizar automaticamente la ratio decidendi, los hechos o los precedentes citados, facilitando la construccion de corpus anotados.
- Analisis de precedentes en bases de datos juridicas: filtrar frases etiquetadas como PrecedentReliedUpon o PrecedentNotReliedUpon permite construir indices de citas jurisprudenciales sin anotacion manual.
- Apoyo a la ensenanza del derecho: visualizar la estructura retorica de una sentencia (hechos, argumentos de las partes, decision) como material didactico para estudiantes.
- Preprocesamiento para modelos mayores: usar las etiquetas de rol como caracteristicas de entrada para un sistema de resumen o de recuperacion de sentencias, aprovechando que el modelo es pequeno y rapido.
- Investigacion en NLP juridico de bajo recurso: servir de linea base reproducible (codigo y notebook publicados) para comparar tecnicas de adaptacion como LoRMA+ en dominios con pocos datos.
- Clasificacion de documentos de derecho corporativo y de tecnologias de la informacion en ingles: es el unico ambito validado (Corporate Law e IT), por lo que es adecuado para pilotos de analisis en esos dos dominios.
- Deteccion de la decision final del tribunal: la etiqueta RulingByPresentCourt (F1 0,60 en desarrollo) permite extraer el fallo dispositivo de sentencias de forma automatica en pipelines de analisis.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 test oficial | 0,4460 (precision 0,4703, recall 0,4779), puesto 98 de 129 |
| Macro-F1 desarrollo | 0,436 (Corporate Law 0,348, IT 0,499) |
| F1 por rol en desarrollo (mejores) | Statute 0,78; Fact 0,63; RulingByPresentCourt 0,60; RatioOfTheDecision 0,57 |
| F1 por rol en desarrollo (peores) | PrecedentNotReliedUpon 0,23; None 0,19 |
| Roles no evaluados | Dissent y PrecedentOverruled no aparecen en el conjunto de desarrollo |

Verificacion: sobre las 2.142 frases de desarrollo, los ids de tokens coinciden con la cache de entrenamiento, el 99,9% de las etiquetas predichas coinciden con las predicciones guardadas y el Macro-F1 de desarrollo es 0,4363 frente a 0,4359 del run original (la diferencia se atribuye a fp16 en T4 frente a fp32 en CPU).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,2 GB en safetensors; en fp32 los 58,7 M de parametros ocupan aproximadamente 0,24 GB, por lo que cabe con holgura en cualquier GPU consumer y en CPU.
- GPU recomendadas: ninguna en particular; se entreno en una Tesla T4. Funciona en RTX 4090, RTX 3060 o incluso en CPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM libre.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unico metodo documentado). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el uso de `custom_code` y atencion bidireccional complica la conversion a GGUF.
- Latencia y throughput: no disponibles. El entrenamiento completo (5 epocas con early stopping, checkpoint de la epoca 2) tardo unos 9 minutos en una T4 con precision mixta.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El modelo es una adaptacion especifica de indian-legal-lm-58m para una tarea de 13 clases sobre sentencias indias; no se dispone de datos de otros sistemas de etiquetado de roles retoricos (como los basados en Legal-BERT o modelos juridicos indios) para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Rendimiento desigual por rol: Macro-F1 global de aproximadamente 0,45; Statute (0,78), Fact (0,63), RulingByPresentCourt (0,60) y RatioOfTheDecision (0,57) funcionan mejor, mientras que PrecedentNotReliedUpon (0,23) y None (0,19) son debiles. Dissent y PrecedentOverruled no aparecen en desarrollo y no estan evaluados.
- Solo dos dominios: entrenado con sentencias de Corporate Law e IT en ingles; otras areas del derecho no estan validadas.
- La segmentacion en frases corre a cargo del usuario: los resultados dependen de dividir las frases igual que en los datos de entrenamiento.
- Requiere `trust_remote_code=True` por la atencion bidireccional del backbone, lo que implica ejecutar codigo del repositorio.
- Licencia restrictiva: los pesos se comparten con permiso de Exploration Lab, pero no se ha elegido licencia open source; para usos mas alla de investigacion y docencia o antes de redistribuir los pesos hay que pedir permiso al autor por la pestana Community.
- El conjunto de datos de entrenamiento (Exploration-Lab/CS-781-Capstone) es gated.
- No es asesoramiento legal.
- Riesgo de alucinacion no aplica en el sentido generativo (es un clasificador), pero si hay riesgo de etiquetado erroneo en roles poco representados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/akashiitkanpur/indian-legal-lm-58m-rhetorical-roles
- Modelo base: https://huggingface.co/akashiitkanpur/indian-legal-lm-58m
- Codigo de entrenamiento (notebook fase 3): https://github.com/akashiitkanpur/cs781-capstone/tree/main/phase3_rhetorical_roles
- Dataset de entrenamiento (gated): https://huggingface.co/datasets/Exploration-Lab/CS-781-Capstone
