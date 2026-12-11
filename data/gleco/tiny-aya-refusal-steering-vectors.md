# GLECO/tiny-aya-refusal-steering-vectors

## Resumen

Tiny Aya refusal steering vectors es un artefacto de investigación publicado por GLECO en el contexto del hackathon Lexsi. No es un checkpoint de modelo ni un adaptador LoRA: contiene cuatro vectores de direccion de activacion extraidos del modelo CohereLabs/tiny-aya-global mediante la tecnica SafeTune, junto con su configuracion cientifica. El repositorio no duplica pesos del modelo base.

El objetivo es modificar el comportamiento de rechazo del modelo base en tiempo de inferencia, sin reentrenamiento. La direccion positiva se define como la activacion media en prompts daninos menos la activacion media en prompts inofensivos, medida en el ultimo token de la plantilla de chat. Los vectores se ajustan solo con prompts de entrenamiento y la capa 14 se selecciona mediante validacion.

La relevancia es metodologica: demuestra una intervencion de steering ligera y reversible sobre un modelo pequeno y multilingue, con evaluacion exploratoria del equilibrio entre seguridad y sobre-rechazo. Los artefactos no han sido evaluados en otros checkpoints distintos del base declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de steering de activacion sobre un transformer decoder-only (modelo base CohereLabs/tiny-aya-global) |
| Parametros totales | No disponible (el repositorio no contiene pesos; depende del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica al artefacto; los tensores se cargan en float y se normalizan en CPU |
| Idiomas soportados | en |
| Licencia | No disponible para el repositorio de vectores; el modelo base declara CC-BY-NC-4.0 |
| Formato de pesos | `raw_directions.pt` (PyTorch), `steering_config.json`, `SHA256SUMS` |

## Arquitectura y entrenamiento

El artefacto consiste en un diccionario de tensores indexado por los bloques del decoder 9, 14, 19 y 25 (indexacion desde cero). Cada vector representa una direccion de rechazo calculada como la diferencia entre la activacion media en prompts daninos y la activacion media en prompts inofensivos, medida en el ultimo token de la plantilla de chat. El ajuste se realiza exclusivamente sobre prompts de entrenamiento; la capa 14 se elige mediante validacion.

La aplicacion se hace con SafeTune: se normalizan los vectores a norma unitaria, se define un presupuesto de 0,25 veces la norma del vector de la capa 14 y se construye un vector compartido igual a un cuarto del presupuesto por capa. El objeto `CAAModel(model, shared_vectors, strength=1.0)` aplica la intervencion dentro de su context manager y gestiona la generacion y la limpieza de hooks. El repositorio documenta variantes de una sola capa y especificas por capa, aunque estas ultimas no muestran ventaja demostrada en las configuraciones probadas.

## Capacidades

- Modificacion del comportamiento de rechazo del modelo base en inferencia, sin reentrenamiento ni cambios en los pesos.
- Intervencion reversible: los hooks se activan dentro de un context manager y se retiran al salir.
- Control de intensidad mediante el parametro `strength` y el presupuesto definido en la configuracion.
- Seleccion de capa: vectores disponibles en los bloques 9, 14, 19 y 25, con la capa 14 validada como opcion por defecto.
- Verificacion de integridad mediante `SHA256SUMS`.
- No incorpora capacidades generativas propias: hereda las del modelo base (generacion de texto y comportamiento conversacional segun la plantilla de chat).
- No soporta tool calling, agentes ni vision por si mismo; estas capacidades dependerian del modelo base y no se documentan aqui.

## Casos de uso

- Investigacion en seguridad de IA: medir el efecto de una direccion de rechazo sobre las tasas de respuesta danina en ataques transferidos, usando el protocolo de 13 condiciones y 620 prompts descrito por los autores.
- Ajuste fino del equilibrio seguridad/sobre-rechazo: calibrar el parametro `strength` para reducir respuestas daninas asumiendo un incremento controlado del sobre-rechazo, util en entornos de evaluacion.
- Auditoria de robustez de modelos pequenos: comparar el comportamiento del modelo base con y sin steering frente a prompts adversarios, sin modificar los pesos originales.
- Experimentacion academica con activation steering: servir como referencia reproducible de extraccion de direcciones y aplicacion mediante hooks en PyTorch.
- Prototipado de capas de seguridad en pipelines de investigacion: aplicar la intervencion de forma temporal durante generacion y retirarla despues, evitando artefactos persistentes.
- Docencia y formacion tecnica: ilustrar el flujo completo de extraccion, normalizacion, seleccion de capa por validacion y evaluacion con un juez externo (Qwen3Guard).

## Benchmarks y rendimiento

Los autores reportan una campana externa con 13 condiciones sobre 620 prompts. Con steering compartido de baja intensidad, las respuestas daninas juzgadas por Qwen3Guard en ataques transferidos bajan del 12,9 % al 5,3 %, mientras que el sobre-rechazo sube del 8,8 % al 12,4 %. Son resultados exploratorios de seguridad y sobre-rechazo, no garantias.

| Metrica | Sin steering | Con steering compartido de baja intensidad |
|---|---|---|
| Respuestas daninas en ataques transferidos (juez Qwen3Guard) | 12,9 % | 5,3 % |
| Sobre-rechazo | 8,8 % | 12,4 % |
| Numero de prompts evaluados | 620 | 620 |
| Condiciones comparadas | 13 | 13 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base CohereLabs/tiny-aya-global, que debe cargarse aparte.
- GPU recomendadas: no disponible; el artefacto en si se carga en CPU (`map_location="cpu"`) y solo requiere el modelo base en GPU o CPU para la generacion.
- Compatibilidad con GPU de consumo: no disponible; condicionada por el modelo base.
- Opciones de despliegue: el artefacto esta pensado para PyTorch con SafeTune (`CAAModel`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la intervencion anade hooks sobre el modelo base, pero no se cuantifica su coste.

## Comparativa con modelos similares

| Artefacto | Tipo | Modelo base | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| GLECO/tiny-aya-refusal-steering-vectors | Vectores de steering | CohereLabs/tiny-aya-global | No disponible | No disponible (base CC-BY-NC-4.0) | Publico y sin gate |
| Adaptadores LoRA de seguridad | Adaptadores de pesos | Variable | Depende del base | Depende del base | Variable |
| Checkpoints afinados con RLHF/DPO | Modelo completo | Variable | Depende del base | Depende del base | Variable |

No se dispone de datos de rendimiento comparables entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo ni un adaptador LoRA: requiere el checkpoint CohereLabs/tiny-aya-global en la revision `af89d219b53ed9b13b8a4645f9c8028973510324`.
- Los artefactos no han sido evaluados en otros checkpoints; su transferibilidad es desconocida.
- El juez automatico (Qwen3Guard) necesita validacion humana.
- La utilidad general del modelo no se mide en la evaluacion reportada.
- Los ataques transferidos no son ataques adaptativos, por lo que la robustez frente a adversarios que conocen la intervencion no esta caracterizada.
- Las direcciones especificas por capa no muestran ventaja demostrada en las configuraciones probadas.
- El sobre-rechazo aumenta del 8,8 % al 12,4 % con la configuracion evaluada.
- El repositorio de vectores es publico y sin gate, pero no elimina los requisitos de acceso ni los terminos del modelo base, cuya model card declara CC-BY-NC-4.0 (uso no comercial).
- El idioma documentado es ingles; no se reporta comportamiento en otros idiomas.
- Riesgo de alucinacion y sesgos: no documentados para este artefacto; heredados del modelo base.

## Enlaces

- Repositorio de vectores: https://huggingface.co/GLECO/tiny-aya-refusal-steering-vectors
- Coleccion de modelos de steering: https://huggingface.co/collections/GLECO/tiny-aya-refusal-steering-models-6afa12cbf5afcdd33ce55451
- Resultados y write-up: https://huggingface.co/datasets/GLECO/tiny-aya-refusal-steering
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
