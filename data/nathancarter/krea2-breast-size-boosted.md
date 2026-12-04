# NathanCarter/krea2-breast-size-boosted

## Resumen

Krea 2 breast size slider, boosted copies es un adaptador LoRA derivado del modelo base krea2, publicado por el usuario NathanCarter en Hugging Face. No se trata de un modelo fundacional, sino de un ajuste fino de bajo rango pensado para modificar un atributo concreto de la generacion de imagenes: el tamano del pecho en las figuras generadas. El repositorio contiene dos copias del LoRA original de Loraholic (`breast_size_v2_krea2_loraholic.safetensors`), en las que se han multiplicado por 8 y por 20 todos los tensores `lora_B`, dejando intactos `lora_A` y el resto de tensores.

La motivacion declarada es practica: muchas plataformas de inferencia limitan la fuerza del LoRA a un valor maximo de 1, de modo que el autor ofrece versiones "amplificadas" para sortear esa restriccion. Con el fichero x8, una fuerza `s` aplicada en la plataforma equivale a `8 * s` sobre el original; con el x20, equivale a `20 * s`. El repositorio ocupa aproximadamente 0,1 GB y no incluye pipeline declarado, idiomas soportados ni documentacion tecnica adicional.

Es relevante para desarrolladores e investigadores que trabajen con pipelines de difusion sobre krea2 y necesiten caracterizar como se comporta la amplificacion lineal de tensores `lora_B` en la practica, asi como para quienes evaluen los limites de esta tecnica de "boost" cuando la interfaz de despliegue restringe la escala del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base krea2 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp16/bf16, no confirmado) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. La unica modificacion documentada respecto al LoRA original de Loraholic consiste en multiplicar por 8 y por 20 los tensores `lora_B` de cada modulo adaptado, manteniendo `lora_A` y el resto sin cambios. En la formulacion estandar de LoRA, la actualizacion de pesos se expresa como `W + (alpha/r) * B @ A`; escalar `B` por un factor `k` equivale, en primera aproximacion, a multiplicar por `k` la magnitud de la actualizacion, lo que explica que la fuerza efectiva del adaptador se amplifique en la misma proporcion.

No se proporcionan datos sobre el entrenamiento original (numero de pasos, dataset, resolucion, learning rate, rango `r` ni valor de `alpha`), ni sobre el proceso de boost mas alla del factor aplicado. Tampoco se documenta si la amplificacion se realizo con correccion de norma o normalizacion posterior, lo que es relevante porque el escalado lineal de `B` puede saturar activaciones y degradar la coherencia de la imagen en factores altos.

## Capacidades

- Modificacion de un atributo concreto (tamano del pecho) en la generacion de imagenes con el modelo base krea2.
- Dos niveles de amplificacion seleccionables mediante el fichero: factor 8 y factor 20.
- Compatibilidad con plataformas que limitan la fuerza del LoRA a 1, permitiendo alcanzar intensidades efectivas de 8 y 20.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un adaptador de generacion de imagenes.
- No se documentan capacidades multilingues ni modos especiales (thinking, vision, audio).

## Casos de uso

- Ajuste de atributos en pipelines de generacion de imagenes sobre krea2: cargar el fichero x8 o x20 y fijar la fuerza del LoRA en la interfaz para obtener una intensidad efectiva controlada, util cuando la plataforma no permite valores superiores a 1.
- Evaluacion comparativa de tecnicas de boost de LoRA: usar ambos ficheros para medir como escala la intensidad del efecto y en que punto aparecen artefactos, saturacion o perdida de coherencia.
- Pruebas de robustez en plataformas de inferencia: verificar si el limite de fuerza a 1 puede eludirse con adaptadores amplificados y documentar el comportamiento resultante.
- Reproduccion de resultados de la comunidad: replicar configuraciones publicadas en Civitai (IDs 2540187 y 3131773) sobre el LoRA original, sustituyendo el fichero por la version amplificada cuando sea necesario.
- Investigacion sobre edicion de atributos en modelos de difusion: analizar la relacion entre el factor de escala de `lora_B` y la magnitud del cambio visual, con dos puntos de medida (8 y 20).
- Integracion en entornos de prototipado artistico: generar variaciones controladas de un atributo concreto dentro de un flujo de trabajo creativo, siempre que se respete la licencia y las condiciones de uso del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende enteramente del modelo base krea2, no del adaptador. El repositorio del LoRA ocupa aproximadamente 0,1 GB, por lo que el peso anadido es marginal.
- GPU recomendadas: no disponible para el adaptador; vendran determinadas por los requisitos de krea2.
- Cabe en GPU consumer: no disponible sin conocer los requisitos del modelo base.
- Opciones de despliegue: cualquier runtime que soporte LoRA en safetensors sobre krea2 (por ejemplo, ComfyUI o Automatic1111, si krea2 esta soportado); no se confirma compatibilidad explicita en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| krea2-breast-size-boosted (este) | LoRA sobre krea2, boost x8/x20 | no disponible | no disponible | no disponible | other | Hugging Face |
| breast_size_v2_krea2_loraholic | LoRA original sobre krea2 | no disponible | no disponible | no disponible | no disponible | Civitai (2540187 / 3131773) |
| Modelo base krea2 | Modelo de difusion | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere el modelo base krea2 para funcionar.
- La amplificacion lineal de `lora_B` por 8 y por 20 puede saturar activaciones y producir artefactos, perdida de coherencia o sobreestimulacion del atributo; no se documenta ninguna validacion visual ni metrica objetiva.
- No hay informacion sobre sesgos, tasas de alucinacion (concepto poco aplicable a difusion, pero si a la fidelidad del atributo) ni evaluaciones de calidad.
- La licencia es "other": no se especifican los terminos exactos, por lo que el uso comercial no esta garantizado y debe verificarse con el autor y con la licencia del modelo base y del LoRA original.
- El contenido del adaptador esta orientado a la modificacion de un atributo corporal concreto; su uso debe atenerse a las politicas de contenido de la plataforma de despliegue y a la legislacion aplicable.
- No se documentan idiomas, contexto ni cuantizaciones, por lo que no puede evaluarse su comportamiento fuera del caso de uso previsto.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/NathanCarter/krea2-breast-size-boosted
- LoRA original en Civitai: https://civitai.com/models/2540187
- LoRA original en Civitai (referencia alternativa): https://civitai.com/models/3131773
