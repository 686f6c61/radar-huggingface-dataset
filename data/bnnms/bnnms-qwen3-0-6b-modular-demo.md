# bnnms/bnnms-qwen3-0.6b-modular-demo

## Resumen

`BNNMS/bnnms-qwen3-0.6b-modular-demo` es un paquete de investigacion experimental publicado por BNNMS que implementa el llamado formato 4 de redes neuronales modulares: modulos residuales «acoplables y desacoplables» que se montan sobre un modelo base congelado, en este caso `Qwen/Qwen3-0.6B-Base` (revision fijada `da87bfb608c14b7cf20ba1ce41287e8de496c0cd`). El bundle no incluye los pesos del modelo base, sino dos ficheros `.f4.safetensors` con un total de 6.423.553 parametros adicionales distribuidos en tres componentes: `assistant_residual` (3.211.264), `termination` (1.025) y `math_residual` (3.211.264).

El objetivo del experimento es demostrar que se pueden anadir capacidades de asistente y de aritmetica exacta sin reentrenar el modelo fundacional y sin degradar su comportamiento original: al desacoplar todos los modulos, los logits vuelven a coincidir exactamente con los del modelo base (`max_abs_delta = 0.0`). Requiere la libreria propietaria `bnnms-modular-pytorch-ie` en version `0.1.0a2` o superior y un contrato de formato 4 documentado publicamente dentro del motor de inferencia.

Su relevancia es fundamentalmente metodologica: propone una alternativa al fine-tuning clasico (LoRA, adaptadores) basada en modulos residuales con dependencias declaradas, activacion explicita y desacoplamiento transaccional en tiempo de ejecucion. El estado de calificacion declarado por el autor es `experimental`, y el proyecto no tiene relacion con Qwen, Alibaba Cloud, Databricks, OpenAssistant ni Anthropic.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-0.6B-Base) con modulos residuales externos acoplables y desacoplables (formato 4) |
| Parametros totales | 0.6B en el modelo fundacional (Qwen3-0.6B-Base) + 6.423.553 parametros en los modulos del bundle |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (los modulos se distribuyen en safetensors sin cuantizar; el CLI documentado se ejecuta en CPU) |
| Idiomas soportados | No disponibles |
| Licencia | `apache-2.0-with-dolly-cc-by-sa-3.0-notice` (tag `license: other`, con aviso en `NOTICE`) |
| Formato de pesos | `safetensors` (ficheros `.f4.safetensors` para los modulos; `model.safetensors` para el modelo base) |

Detalle de los componentes incluidos en el bundle:

| Fichero | ID logico | Componentes | Parametros | Tamano (B) |
|---|---|---|---:|---:|
| `modules/assistant-composite.f4.safetensors` | `assistant` | `assistant_residual` (3.211.264), `termination` (1.025) | 3.212.289 | 12.857.604 |
| `modules/math-original.f4.safetensors` | `math` | `math_residual` (3.211.264) | 3.211.264 | 12.852.336 |

## Arquitectura y entrenamiento

El modelo base es Qwen3-0.6B-Base, un transformer denso de 0,6 mil millones de parametros. Sobre el se aplican modulos residuales en formato 4, que el repositorio describe como paquetes de capacidad independientemente acoplables y desacoplables. El grafo de dependencias es explicito: `assistant/assistant_residual` no tiene dependencias; `assistant/termination` depende de `assistant/assistant_residual`; y `math/math_residual` depende asimismo de `assistant/assistant_residual`. Las dependencias padre nunca se activan de forma automatica: el usuario debe declarar la composicion completa mediante `--components`.

La model card documenta los puntos de entrenamiento de cada modulo en pasos: `assistant_residual` en el paso 800, el modulo experimental de terminacion `B7.7` (residual sobre el logit de EOS) en el paso 300 y `math_residual` en el paso 1500. El modulo matematico se describe como entrenado sobre aritmetica y algebra exactas de caracter sintetico. No se proporcionan datos sobre volumen de tokens, composicion del dataset ni sobre si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica principal es la reversibilidad exacta: el desacoplamiento completo restaura los logits del modelo fundacional con una diferencia absoluta maxima de `0.0`, y deja inalterada la huella de tensores densos `59b3c212a4086cd7b63df7d54a8e6597971ea802e12b5e03b11e24f4f8fe56f6`. El CLI permite ademas acoplar y desacoplar componentes de forma transaccional sin reiniciar el proceso, rechazando cualquier desacoplamiento que deje huerfano a un modulo dependiente.

## Capacidades

- Generacion de texto autoregresiva sobre el modelo base Qwen3-0.6B-Base.
- Modo asistente: el modulo `assistant_residual` anade comportamiento de asistente sobre el modelo base, que es una version pre-entrenada sin ajuste instruccional.
- Control de terminacion: el modulo experimental `B7.7` actua sobre el logit de EOS para forzar una parada natural de la generacion. En las cinco prompts de desarrollo reproducidas en la model card, todas terminan con `|im_end|`.
- Aritmetica y algebra exactas: `math_residual` anade capacidad de calculo exacto sintetico, tratada como el segundo ejemplo de capacidad acoplable.
- Composicion dinamica en tiempo de ejecucion: acoplamiento y desacoplamiento transaccional de componentes mediante comandos del CLI interactivo.
- Soporte de plantilla de chat con las etiquetas think: es obligatorio pasar `--no-thinking` en CLI, `enable_thinking=False` en la API de Python o `chat_template_kwargs: {"enable_thinking": false}` en la API HTTP. Si se omite, se pierden los tokens prefijo `[151667, 271, 151668, 271]` y el modelo emite `|im_end|` de inmediato.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles en la documentacion proporcionada.
- Multilinguismo: no disponible (el campo de idiomas del repositorio figura como no disponible).
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion en redes modulares: reproducir el experimento de acoplamiento y desacoplamiento sobre Qwen3-0.6B-Base para validar que la eliminacion de modulos restaura los logits originales (`max_abs_delta = 0.0`) y comparar la huella de tensores densos contra la referencia publicada.
- Evaluacion de tecnicas alternativas a LoRA: servir de linea base para comparar el formato 4 con adaptadores de bajo rango en terminos de parametros anadidos (6,4 M frente a los rangos tipicos de LoRA) y de reversibilidad del modelo base.
- Pruebas de composicion condicional de capacidades: usar el CLI interactivo para activar y desactivar `assistant`, `termination` y `math` sin reiniciar el proceso, verificando el rechazo transaccional de combinaciones invalidas como desacoplar `assistant_residual` con `math_residual` activo.
- Verificacion de integridad de artefactos: aplicar los ficheros `*.sha256`, `foundation-identity.json.sha256` y `manifest.json.sha256` para auditar en pipelines de investigacion que los modulos y el modelo base son exactamente los versionados.
- Experimentos en CPU y en entornos sin GPU: el quickstart documentado se ejecuta con `--cpu` y `--max-new-tokens 48`, lo que permite validar el flujo completo en una maquina sin acelerador antes de escalar a GPU.
- Docencia y divulgacion sobre arquitecturas acoplables: el ejemplo de modulos de 3,2 M de parametros sobre un modelo de 0,6 B resulta manejable para explicar conceptos de dependencias declaradas, activacion explicita y separacion entre pesos fundacionales y capacidades.
- Validacion de plantillas de chat: comprobar el efecto de `--no-thinking` frente a la omision del prefijo de las etiquetas think sobre la generacion inmediata de `|im_end|`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo recoge la reproduccion de cinco prompts de desarrollo en modo greedy y CPU con `--no-thinking`, de las que la informacion proporcionada incluye integramente una: `authored-development-instruction-0115`, con modulos activos `assistant + B7.7`, 11 tokens generados, terminacion con `|im_end|` y salida `indigo / linen / nectar / opal`. El resto de prompts y sus salidas aparecen truncados en la informacion facilitada.

## Requisitos de hardware

- El modelo base pesa 1.192.135.096 bytes en `model.safetensors` (en torno a 1,2 GB en precision nativa); los dos modulos ocupan 12.857.604 y 12.852.336 bytes respectivamente, es decir, unos 25,7 MB adicionales en total.
- El quickstart verificado ejecuta la inferencia en CPU con `--cpu`, por lo que el flujo funcional no necesita GPU.
- VRAM estimada para inferencia en GPU: no disponible en la informacion proporcionada; a partir del tamano del checkpoint (en torno a 1,2 GB de pesos), una tarjeta consumer de 8 GB o superior deberia acomodar el modelo en precision nativa, pero no hay cifras oficiales.
- GPU recomendadas: no disponibles.
- El fichero del modelo base se distribuye sin cuantizar en safetensors; no se documentan variantes GGUF en este repositorio.
- Opciones de despliegue: el unico runtime documentado es `bnnms-ie` (version `0.1.0a2` o superior), con CLI interactivo, API de Python (parametro `enable_thinking`) y API HTTP (parametro `chat_template_kwargs`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

Pasos del quickstart documentado:

```bash
hf download Qwen/Qwen3-0.6B-Base \
  --revision da87bfb608c14b7cf20ba1ce41287e8de496c0cd \
  --local-dir ./models/Qwen3-0.6B-Base

hf download BNNMS/bnnms-qwen3-0.6b-modular-demo \
  --local-dir ./models/bnnms-qwen3-0.6b-modular-demo

(cd ./models/bnnms-qwen3-0.6b-modular-demo && sha256sum -c foundation-identity.json.sha256 manifest.json.sha256)
(cd ./models/bnnms-qwen3-0.6b-modular-demo/modules && sha256sum -c *.sha256)

mkdir -p ./models/Qwen3-0.6B-Base/modules
cp ./models/bnnms-qwen3-0.6b-modular-demo/modules/*.f4.safetensors ./models/Qwen3-0.6B-Base/modules/

bnnms-ie ./models/Qwen3-0.6B-Base \
  --no-config --cpu --no-thinking \
  --max-new-tokens 48 \
  --components assistant/assistant_residual,assistant/termination,math/math_residual
```

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones publicadas en la informacion proporcionada. La tabla siguiente recoge unicamente datos verificables de identificacion, licencia y disponibilidad.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BNNMS/bnnms-qwen3-0.6b-modular-demo | 0,6 B base + 6,4 M en modulos | No disponible | `apache-2.0-with-dolly-cc-by-sa-3.0-notice` | Hugging Face, requiere el runtime `bnnms-ie` |
| Qwen/Qwen3-0.6B-Base | 0,6 B | No disponible | Apache-2.0 | Hugging Face, pesos completos |
| Alternativas de adaptacion tipo LoRA sobre Qwen3-0.6B-Base | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Estado declarado `experimental`: no es un modelo de produccion y la propia model card lo describe como una demostracion de investigacion independiente.
- No se incluyen los pesos del modelo base; sin descargar `Qwen/Qwen3-0.6B-Base` en la revision exacta `da87bfb608c14b7cf20ba1ce41287e8de496c0cd`, el bundle no funciona.
- Dependencia de una libreria propietaria y versionada (`bnnms-modular-pytorch-ie` `0.1.0a2` o superior) y de `bnnms-ie` `0.1.0a2`, que anade el soporte de `--no-thinking`; versiones anteriores no son compatibles.
- Si se omite la desactivacion del modo pensamiento en el CLI, la API de Python o la API HTTP, el modelo emite `|im_end|` de forma inmediata y la generacion queda inutilizada.
- El grafo de dependencias no se resuelve automaticamente: seleccionar `math/math_residual` sin `assistant/assistant_residual` o desacoplar `assistant/assistant_residual` con un modulo dependiente activo provoca un rechazo transaccional.
- Licencia `other` con aviso adicional de CC BY-SA 3.0 (Dolly) en el fichero `NOTICE`; las condiciones exactas de uso comercial deben revisarse en `https://huggingface.co/bnnms/bnnms-qwen3-0.6b-modular-demo/blob/main/NOTICE`.
- El modelo base es una version pre-entrenada sin ajuste instruccional; el comportamiento de asistente depende por completo del modulo acoplado, cuyo entrenamiento se documenta solo por numero de pasos.
- El modulo de terminacion `B7.7` se etiqueta explicitamente como experimental y actua sobre el logit de EOS.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- El repositorio figura con 0 descargas y 0 likes y un tamano declarado de 0.0 GB (solo contiene modulos y metadatos, no los pesos base).
- El proyecto no esta afiliado, patrocinado ni respaldado por Qwen, Alibaba Cloud, Databricks, OpenAssistant ni Anthropic.

## Enlaces

- Hugging Face: https://huggingface.co/bnnms/bnnms-qwen3-0.6b-modular-demo
- Aviso de licencia: https://huggingface.co/bnnms/bnnms-qwen3-0.6b-modular-demo/blob/main/NOTICE
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Revision fijada del modelo base: `da87bfb608c14b7cf20ba1ce41287e8de496c0cd`
- Contrato normativo del formato 4: `docs/qwen3-format4-normative.md` dentro del motor de inferencia `bnnms-ie` (no se proporciona URL publica)
- Prompts de demostracion: `demo/prompts.json` (no se proporciona URL publica)
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada
