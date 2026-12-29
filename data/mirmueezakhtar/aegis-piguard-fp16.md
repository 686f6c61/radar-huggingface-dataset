# MirMueezAkhtar/aegis-piguard-fp16

## Resumen

aegis-piguard-fp16 es una copia no oficial en ONNX de 16 bits del clasificador PIGuard de leolee99, especializado en deteccion de prompt injection en texto en ingles. La publica MirMueezAkhtar como artefacto derivado para un proyecto de estudiante con poca memoria RAM, y no ha sido revisada por los autores originales del modelo.

El modelo resuelve una tarea concreta de seguridad: clasificar un prompt en texto como benigno o como intento de inyeccion, mediante un pipeline de `text-classification` sobre un backbone tipo transformer (no se detalla la arquitectura exacta en la informacion disponible). La unica modificacion respecto al original es la conversion de pesos de 32 a 16 bits y su empaquetado en un grafo ONNX, ademas de eliminar los pesos del pooler no utilizados, sin reentrenamiento adicional.

Es relevante ahora por su perfil de despliegue: con un repositorio de 0,4 GB y formato ONNX FP16, puede integrarse como una capa de filtrado ligera en pipelines de moderacion de LLM o agentes, en entornos con limites estrictos de memoria, con una licencia MIT permisiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura exacta no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`), acompanado de `tokenizer.json` y `config.json` |

## Arquitectura y entrenamiento

El artefacto es una copia cuantizada a FP16 y exportada a ONNX del modelo base leolee99/PIGuard (revision `dd78b24e330193a22d2293ac66922dd4f982f563`), un clasificador de texto en ingles para deteccion de prompt injection. No se realizo entrenamiento adicional: los pesos simplemente se redondearon de 32 a 16 bits y se almacenaron en un grafo ONNX, y se eliminaron los pesos del pooler no usados en inferencia.

Como verificacion de fidelidad, el autor reporta que sobre 848 prompts la mayor diferencia de puntuacion respecto al modelo ONNX de 32 bits fue de 0,0042. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, tecnicas de alineacion (RLHF/DPO) ni innovaciones arquitectonicas del modelo original.

## Capacidades

- Clasificacion de texto en ingles para detectar prompt injection en entradas de usuario.
- Salida de puntuacion de confianza utilizable para aplicar un umbral configurable.
- Inferencia en FP16 mediante ONNX Runtime, apta para CPUs y GPUs con poca memoria.
- Pensado como capa intermedia dentro de un sistema de seguridad mayor: filtrado previo a un LLM, moderacion de chatbots o validacion de prompts en agentes.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Filtrado de entradas en chatbots: aplicar el clasificador antes de enviar el prompt al LLM y bloquear o marcar los que superen un umbral de probabilidad de inyeccion.
- Defensa en profundidad en agentes: ejecutar el modelo como una de varias capas (junto a reglas, filtros de salida y permisos de herramientas) para reducir el riesgo de desvio de instrucciones.
- Moderacion en APIs publicas: validar solicitudes entrantes en un microservicio ONNX de baja latencia antes de consumir cuota de modelos generativos.
- Prototipos academicos y pruebas de seguridad: reproducir evaluaciones de prompt injection en entornos de laboratorio con recursos limitados.
- Enrutado de riesgo: usar la puntuacion del clasificador para decidir si un prompt debe revisarse manualmente o derivarse a un modelo con guardas mas estrictas.
- Servicio de validacion on-premise: integrar el modelo en aplicaciones desplegadas en hardware modesto sin dependencias de nube, gracias al formato ONNX FP16 y a un tamano de repositorio de 0,4 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica aportada es la diferencia maxima de puntuacion de 0,0042 frente al modelo ONNX de 32 bits sobre 848 prompts.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,4 GB y en FP16 la huella deberia ser inferior a 1 GB de memoria, aunque el numero de parametros no se especifica.
- GPU recomendadas: no disponible; al ser un modelo ONNX de clasificacion puede ejecutarse en CPU o en GPUs consumer basicas.
- Cabe en GPU consumer: si, previsiblemente, dado su tamano de repositorio y formato ONNX FP16 (modelo concreto de GPU no disponible).
- Opciones de despliegue: ONNX Runtime; otras opciones no disponibles.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| aegis-piguard-fp16 | Clasificador ONNX FP16 | no disponible | no disponible | Ingles | MIT | Hugging Face |
| leolee99/PIGuard (modelo base) | Clasificador original | no disponible | no disponible | Ingles | MIT | Hugging Face y GitHub |
| Alternativas de la misma tarea | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Miss attacks: el propio autor advierte de que el modelo pasa por alto algunos ataques de prompt injection, por lo que no debe usarse como unica defensa.
- Falsos positivos: puede bloquear prompts inofensivos; el umbral debe calibrarse con datos propios.
- Copia no oficial: no ha sido producida ni revisada por los autores de PIGuard, con el riesgo de mantenimiento y trazabilidad que ello implica.
- Idiomas: solo en ingles; no se garantiza rendimiento en castellano ni en otros idiomas.
- Contexto: la longitud maxima de entrada no esta documentada.
- Licencia: MIT, permisiva para uso comercial, pero deben respetarse los creditos de los autores originales.
- Entrenamiento: sin reentrenamiento tras la cuantizacion, la perdida de precision es pequena pero no nula (diferencia maxima de 0,0042 en la evaluacion del autor).
- Riesgo de alucinacion aplicable al sistema completo: al ser un clasificador no genera texto, pero su integracion en decisiones automaticas debe acompanarse de revision humana y registro de eventos.

## Enlaces

- Hugging Face: https://huggingface.co/MirMueezAkhtar/aegis-piguard-fp16
- Modelo base: https://huggingface.co/leolee99/PIGuard
- Codigo original: https://github.com/leolee99/PIGuard
