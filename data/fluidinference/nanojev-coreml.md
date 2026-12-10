# FluidInference/nanojev-coreml

## Resumen

NanoJev Core ML conversion source es un repositorio de receta de conversion, no un modelo con pesos. Lo publica FluidInference y contiene los scripts y la configuracion necesarios para convertir a Core ML el modelo upstream C-Tianyu/NanoJev, un modelo de decision orientado a juegos unificados. El repositorio fija la revision `047b927b30882a1138fc504821b82ac145a4b81a` del checkpoint original y registra su hash SHA256, pero no distribuye ni el modelo convertido ni los pesos entrenados.

El interes tecnico esta en que documenta un proceso de exportacion validado: separa el codificador de candidatos (basado en Qwen3) y la cabeza de decision en dos paquetes Core ML distintos, de modo que un unico backbone sirve para los tres tipos de pregunta del modelo (Choice, Boolean y Score). La validacion local en FP16 con contexto L128 y K4 alcanzo paridad nativa con un error maximo de logits de `1.67e-6` y selecciono la misma respuesta que PyTorch en las tres peticiones.

Es relevante ahora porque ejemplifica el patron de publicar recetas de conversion reproducibles cuando la licencia de los pesos impide su redistribucion, y porque aporta cifras concretas de paridad numerica entre PyTorch y Core ML en un modelo de decision de ~596 millones de parametros. No debe confundirse con un artefacto listo para produccion: los paquetes Core ML permanecen en local y el propio autor advierte que no reproducen la puntuacion de 26.19 del tracker sin una verificacion de identidad del checkpoint y una ejecucion oficial del suite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con codificador de candidatos basado en Qwen3, cabeza escalar entrenada y atencion especifica por Choice sobre el conjunto completo de candidatos |
| Parametros totales | 596.250.498 (incluyendo cabezas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | L128 en la exportacion validada (contexto nativo del modelo upstream: no disponible) |
| Tipos de cuantizacion | FP16 en la exportacion validada; otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | `LICENSE-CODE` cubre solo los scripts de conversion de este repositorio; la licencia de redistribucion de los pesos entrenados de NanoJev no esta declarada |
| Formato de pesos | Core ML (paquetes `.mlpackage`); no se incluyen pesos en el repositorio |

## Arquitectura y entrenamiento

El modelo upstream NanoJev es un modelo de decision para juegos unificados. Su arquitectura combina un codificador de candidatos derivado de Qwen3, una cabeza escalar entrenada y un mecanismo de atencion especifico de Choice que opera sobre el conjunto completo de candidatos. El modelo soporta tres rutas de salida: Choice (seleccion entre opciones), Boolean (verdadero/falso) y Score (puntuacion escalar). La receta de conversion preserva las tres.

La exportacion separa el codificador de candidatos y la cabeza de decision en dos paquetes Core ML independientes, de forma que un unico backbone atiende los tres tipos de pregunta. El paquete del codificador ocupa aproximadamente 1,1 GiB y la cabeza compartida unos 420 KiB. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la model card del repositorio de conversion no los detalla y el upstream no se ha verificado en esta ficha.

## Capacidades

- Razonamiento de decision sobre conjuntos de candidatos: selecciona una opcion entre varias (ruta Choice) mediante atencion sobre el conjunto completo.
- Clasificacion booleana: responde preguntas de verdadero/falso (ruta Boolean).
- Puntuacion escalar: asigna una puntuacion numerica a una entrada (ruta Score).
- Codificacion de candidatos con backbone Qwen3, reutilizable para las tres rutas de salida.
- Exportacion a Core ML con paridad numerica verificada frente a PyTorch en FP16.
- Generacion de texto libre, codigo, matematicas, vision, tool calling, agentes o capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de modelos de decision en dispositivos Apple: la receta permite generar paquetes Core ML y ejecutar el modelo en el stack nativo de Apple Silicon, util para prototipos de agentes que deciden entre acciones discretas.
- Jugadores automaticos y agentes de juego: las rutas Choice y Score encajan en la seleccion de movimientos o la valoracion de estados en entornos de juegos unificados.
- Validacion de pipelines de conversion: los scripts y el fichero `assets.lock.json` sirven como plantilla reproducible para exportar modelos PyTorch a Core ML con verificacion de paridad y hash del checkpoint.
- Clasificacion binaria en local: la ruta Boolean permite filtros y verificaciones de verdadero/falso sin salir del dispositivo, con un paquete de cabeza de apenas 420 KiB.
- Investigacion sobre licencias de pesos: el repositorio documenta el caso de un modelo cuyo codigo es MIT pero cuyos pesos no tienen licencia de redistribucion declarada, util como referencia para decisiones de publicacion.
- Benchmarking de paridad numerica: las metricas de error de logits y de probabilidad permiten comparar implementaciones Core ML frente a PyTorch en modelos de decision de tamano medio.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Error maximo de logits (FP16, L128/K4, Choice/Boolean/Score) | 1.67e-6 |
| Error maximo de probabilidad, Choice | 0.003851 |
| Error maximo de probabilidad, Boolean | 0.000847 |
| Error maximo de probabilidad, Score | 0.005882 |
| Coincidencia de respuesta nativa vs Core ML | 3 de 3 peticiones |
| Tamano del paquete codificador | ~1,1 GiB |
| Tamano del paquete cabeza compartida | ~420 KiB |
| Puntuacion del tracker (26.19) | no verificada para este checkpoint; el autor advierte que no debe atribuirse sin comprobacion de identidad y ejecucion oficial del suite |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son pruebas de paridad de conversion, no evaluaciones de calidad del modelo.

## Requisitos de hardware

- VRAM estimada: el codificador FP16 ocupa ~1,1 GiB en disco; la huella en memoria durante inferencia es del orden de unos pocos GiB, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponible. El destino es Core ML, por lo que el hardware objetivo son chips Apple (serie M y A) con Neural Engine o GPU integrada.
- Cabe en GPU de consumo: si, en el ecosistema Apple Silicon; para GPU NVIDIA no se documenta soporte en esta receta.
- Opciones de despliegue: Core ML (paquetes `.mlpackage` generados por el exportador); vLLM, llama.cpp, Ollama o TGI no estan contemplados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos de decision para juegos unificados convertidos a Core ML) ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni modelo convertido: es unicamente una receta de conversion.
- La licencia de redistribucion de los pesos entrenados de NanoJev no esta declarada; `LICENSE-CODE` cubre solo los scripts de FluidInference. No se puede asumir uso comercial de los pesos.
- El checkpoint fijado es mas reciente que el probablemente usado en la entrada del tracker, cuya revision exacta no se ha verificado; la puntuacion de 26.19 no es atribuible a esta receta sin comprobacion.
- Las pruebas de paridad son validaciones de conversion, no evaluaciones de calidad ni del Decision Index o del benchmark de 2048.
- La exportacion validada usa contexto L128 y K4; el comportamiento con contextos mayores no esta documentado.
- No hay informacion sobre sesgos, riesgo de alucinacion, cobertura idiomatica ni limitaciones del modelo upstream en esta ficha.
- El modelo base Qwen conserva su propia licencia, independiente de la de NanoJev y de la de los scripts de conversion.

## Enlaces

- Repositorio de conversion: https://huggingface.co/FluidInference/nanojev-coreml
- Modelo upstream: https://huggingface.co/C-Tianyu/NanoJev
- Revision fijada del upstream: `047b927b30882a1138fc504821b82ac145a4b81a`
- Documentacion interna citada en la model card: `source/README.md`, `source/RESULTS.md`, `source/assets.lock.json`
