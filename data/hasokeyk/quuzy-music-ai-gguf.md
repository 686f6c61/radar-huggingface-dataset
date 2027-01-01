# hasokeyk/quuzy-music-ai-gguf

## Resumen

Quuzy Music AI Mini (repo `hasokeyk/quuzy-music-ai-gguf`) es el modelo de generacion de canciones de la aplicacion Quuzy, orientado a sintesis de musica a partir de texto completamente en dispositivo (on-device), es decir, en el propio telefono. Lo publica el usuario hasokeyk bajo una licencia propia, la Quuzy Music AI Model License, que restringe el uso al interior de la app oficial.

El modelo es un derivado de ACE-Step 1.5 (licencia MIT), destilado para generar en 8 pasos y posteriormente cuantizado. Segun la model card, fue entrenado exclusivamente con salidas generadas por ACE-Step 1.5, sin grabaciones comerciales. El repositorio ocupa 1,4 GB y el artefacto principal, `quuzy-mini-v1.qz`, esta cifrado y solo se abre dentro de la aplicacion Quuzy, por lo que no es cargable con herramientas de terceros.

Su relevancia es limitada para la comunidad: se trata de un artefacto cerrado y cifrado, dominado por restricciones de licencia, pero es un ejemplo de despliegue de generacion musical en movil mediante destilacion y cuantizacion. No se dispone de datos sobre arquitectura interna, parametros ni contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de ACE-Step 1.5) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizado (tipo concreto no disponible) |
| Idiomas soportados | turco (tr), ingles (en) |
| Licencia | Quuzy Music AI Model License (uso solo dentro de la app Quuzy) |
| Formato de pesos | `.qz` cifrado (no cargable fuera de la app); tamano del repo 1,4 GB |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna del modelo. La model card indica que es un derivado de ACE-Step 1.5 bajo licencia MIT, afinado mediante destilacion para generacion en 8 pasos y despues cuantizado. No se especifica el numero de parametros, la composicion de capas ni si emplea un transformer o un esquema hibrido.

El entrenamiento se realizo unicamente sobre salidas del propio ACE-Step 1.5; el autor afirma que no se usaron grabaciones comerciales. No se documentan fases de RLHF, DPO ni otros procedimientos de alineacion. El unico artefacto publicado, `quuzy-mini-v1.qz`, esta cifrado y solo se abre dentro de la aplicacion Quuzy, que lo descarga automaticamente; no puede cargarse con otras herramientas. Para estudiar o ejecutar el modelo original, el autor remite a ACE-Step 1.5.

## Capacidades

- Generacion de musica a partir de texto (text-to-music) en el dispositivo, en 8 pasos de generacion.
- Soporte de dos idiomas en las indicaciones: turco e ingles.
- Ejecucion on-device pensada para movil dentro de la aplicacion Quuzy.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.

## Casos de uso

- Generacion de canciones dentro de la app Quuzy: el modelo produce pistas musicales en el telefono a partir de una indicacion de texto, sin enviar datos a la nube; es el unico uso permitido por la licencia.
- Creacion musical personal en movil: un usuario describe estilo y tematica y obtiene una cancion generada localmente, aprovechando la generacion en 8 pasos para reducir el coste computacional.
- Prototipado de ideas musicales en turco o ingles: util para explorar letras y estilos en esos dos idiomas antes de una produccion mas elaborada.
- Demostraciones de inferencia on-device: sirve como ejemplo de destilacion y cuantizacion de un modelo de musica para ejecucion en dispositivos con recursos limitados.
- Estudio de derivados de ACE-Step 1.5: como referencia de un proceso de destilacion a 8 pasos, aunque el artefacto cifrado impide inspeccionarlo directamente.
- Integracion en flujos de la app Quuzy: generacion bajo demanda dentro de la propia aplicacion, siempre que se respete la restriccion de no reutilizar las canciones con otros sistemas de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repo ocupa 1,4 GB, pero no se indica el reparto entre pesos y otros artefactos).
- GPU recomendadas: no disponible; el destino declarado es la ejecucion en telefono (on-device).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: solo la aplicacion oficial Quuzy; el archivo `.qz` esta cifrado y no puede cargarse con vLLM, llama.cpp, Ollama, TGI ni otras herramientas.
- Latencia y throughput estimados: no disponible; la generacion se realiza en 8 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Quuzy Music AI Mini | no disponible | no disponible | Quuzy Music AI Model License (solo app Quuzy) | cifrado, solo en la app |
| ACE-Step 1.5 | no disponible | no disponible | MIT | abierto, codigo en GitHub |
| Otros modelos text-to-music | no disponible | no disponible | no disponible | no disponible |

ACE-Step 1.5 es el modelo base declarado y la alternativa abierta recomendada por el propio autor; no se dispone de datos de parametros ni de contexto para comparar en detalle. No se identifican otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto `quuzy-mini-v1.qz` esta cifrado y solo se abre dentro de la aplicacion Quuzy; no es posible cargarlo con herramientas externas.
- La licencia restringe el uso al interior de la app oficial y prohibe utilizar las canciones generadas con otros sistemas de IA; cualquier otro uso requiere permiso escrito (seldosbilisim@gmail.com).
- Algunas palabras pueden resultar poco claras o omitirse, y el estilo puede derivar, sobre todo en rap y arabesco.
- No debe usarse para imitar a un cantante real ni para copiar canciones existentes.
- Solo se documentan turco e ingles; no hay informacion sobre otros idiomas.
- No se dispone de datos de arquitectura, parametros ni contexto, lo que impide evaluar su calidad tecnica a partir de la ficha.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hasokeyk/quuzy-music-ai-gguf
- Modelo base ACE-Step 1.5: https://github.com/ace-step/ACE-Step-1.5
