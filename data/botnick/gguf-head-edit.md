# botnick/gguf-head-edit

## Resumen

`botnick/gguf-head-edit` no es un modelo de lenguaje en si, sino un conjunto de herramientas y un estudio tecnico publicado en Hugging Face por el autor `botnick` (vinculado al proyecto Srida.ai) para manipular el *output head* (`output.weight`) de archivos GGUF sin reentrenar el modelo. Incluye scripts en Python puro (CPU, sin GPU) para intercambiar cabezales entre modelos con el mismo vocabulario, extraer el head como matriz float16, ajustar una edicion de rango 1 sobre estados ocultos y exportarla como LoRA en formato GGUF.

El repositorio se presenta explicitamente como un **resultado negativo**: documenta un intento fallido de eliminar fugas de tokens chinos y cirilicos en el modelo Srida v1.1 (derivado de Qwen4-35B-A3B) mediante una edicion del head de 84.884 filas. Ninguna configuracion cumplio el criterio fijado de antemano (reducir al menos un 50 % las fugas reales perdiendo como maximo un 2 % en respuestas solicitadas en chino o ruso).

Su relevancia es metodologica: propone un flujo de trabajo reproducible (simulacion en CPU antes de gastar horas de GPU) y publica los numeros del fracaso, algo poco habitual en la literatura de edicion de modelos. El tamano del repositorio es de 0,0 GB, lo que confirma que contiene codigo y documentacion, no pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: kit de herramientas sobre archivos GGUF (no es un modelo) |
| Parametros totales | No disponible (el modelo objetivo mencionado, Srida v1, deriva de Qwen4-35B-A3B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (opera sobre tensores GGUF existentes; el head se exporta como float16 crudo y como LoRA GGUF) |
| Idiomas soportados | Tailandes (`th`) e ingles (`en`) en la documentacion; los experimentos abordan fugas de chino y cirilico |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (entrada y salida), LoRA en GGUF, matriz float16 cruda para el head |

Componentes incluidos:

| Script | Funcion |
|---|---|
| `headswap.py` | Copia un GGUF base y sustituye el tensor indicado (por defecto `output.weight`) por los bytes de otro archivo, verificando que solo cambian esos tensores |
| `dump_head.py` | Vuelca `output.weight` como matriz float16 cruda para el ajuste |
| `fit_sim.py` | Ajusta una edicion de rango 1 desde estados ocultos guardados y simula el efecto sobre estados no usados en el ajuste |
| `head_lora.py` | Exporta la edicion ajustada como LoRA GGUF, con fuerza seleccionable en ejecucion mediante `--lora-scaled` |
| `srida/` | Scripts de recogida de datos, ajuste y `RESULT.md` del experimento Srida v1.1 (no superado) |
| Requisitos | Python 3.9 o superior, `gguf` y `numpy`, solo CPU |

## Arquitectura y entrenamiento

El mecanismo central es el *output head* (`output.weight`), la matriz que proyecta el estado oculto de la ultima capa en logits sobre el vocabulario. El repositorio explora dos operaciones sin entrenamiento:

1. **Intercambio de cabeza**: insertar en un GGUF el head de otro modelo con el mismo vocabulario, byte a byte. Segun la model card, el modelo base de Srida v1 se construyo asi: Qwen4-35B-A3B sin censura de OpenUncensored con el head en tailandes de centillex (Wisp v3.3).
2. **Edicion de cabeza**: reducir los logits de un grupo de tokens (por ejemplo, todos los tokens chinos) solo cuando el estado oculto indica un error. La edicion es de rango 1, con solucion en forma cerrada, por lo que el ajuste tarda unos segundos y se puede serializar como un LoRA pequeno.

No hay entrenamiento de red neuronal ni datos de preentrenamiento propios: el "ajuste" es una regresion de rango 1 sobre estados ocultos extraidos de un modelo ya existente. El repositorio incluye un simulador en CPU (`examples/make_tiny.py`, vocabulario de 512 tokens, hidden size 64, 2.000 posiciones simuladas) para validar el pipeline en unos 3 segundos antes de pasar a GPU. En el ejemplo publicado, con `T=0.7` y `alpha=8.0`, la masa de probabilidad sobre las filas prohibidas en el grupo `thai+R` cae un 95,2 % (de 0,9908 a 0,0478) mientras el grupo `quote+R` solo pierde un 2,2 %. El autor advierte que ese caso sintetico esta construido para ser separable y que los modelos reales no siempre lo son.

## Capacidades

- Intercambio exacto de tensores `output.weight` entre archivos GGUF con verificacion byte a byte de que no se altera ningun otro tensor.
- Extraccion del head como matriz float16 cruda para analisis o ajuste externo.
- Ajuste en forma cerrada de ediciones de rango 1 sobre estados ocultos, con simulacion del efecto sobre conjuntos de evaluacion no usados en el ajuste.
- Exportacion de la edicion como LoRA GGUF con escala ajustable en tiempo de ejecucion (`--lora-scaled`).
- Simulacion completa en CPU con Python 3.9+ y dependencias minimas (`gguf`, `numpy`).
- Documentacion bilingue tailandes/ingles y publicacion de resultados negativos con los numeros completos.
- No es un modelo generativo: no produce texto, no hace tool calling, no soporta agentes ni razonamiento multi-paso por si mismo.

## Casos de uso

- **Eliminar fugas de idioma no deseado en modelos locales**: el flujo `dump_head.py` -> `fit_sim.py` -> `head_lora.py` permite intentar suprimir tokens de un idioma concreto (por ejemplo, chino o cirilico) en un modelo ajustado a otro idioma, evaluando primero en CPU si la separacion entre contextos erroneos y contextos legitimos es suficiente.
- **Validacion previa barata antes de invertir en GPU**: `fit_sim.py` simula el efecto de la edicion sobre estados ocultos no usados en el ajuste, con metricas de probabilidad del siguiente token, masa de probabilidad en las filas editadas y numero de veces que el argmax cae en esas filas; evita lanzar experimentos largos cuando la senal no separa.
- **Intercambio de cabezales entre modelos del mismo vocabulario**: `headswap.py` permite sustituir el head de un GGUF por el de otro modelo compatible (por ejemplo, un head afinado para tailandes) y verificar que el resto del archivo permanece intacto, util para construir variantes de un modelo base.
- **Investigacion reproducible sobre edicion de modelos**: el repositorio documenta un resultado negativo con criterios fijados de antemano (reduccion de fugas >= 50 % con perdida <= 2 % en respuestas solicitadas), sirviendo como referencia metodologica para otros grupos.
- **Ajuste de LoRA de bajo rango sobre la capa de salida**: `head_lora.py` genera un LoRA GGUF que se puede cargar en `llama.cpp` y escalar en ejecucion, lo que permite activar o desactivar la correccion sin reescribir el modelo base.
- **Analisis forense de sesgos de vocabulario**: extraer el head como float16 permite inspeccionar que filas del vocabulario dominan en determinados contextos y cuantificar sesgos hacia ciertos idiomas o tokens.
- **Prototipado docente**: el ejemplo `examples/quickstart.sh` (unos 3 segundos en CPU) sirve para explicar de forma practica como funciona la proyeccion de salida de un transformer y que se puede modificar sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos cuantitativos publicados son del experimento Srida v1.1 y del simulador integrado:

| Experimento | Metrica | Resultado |
|---|---|---|
| Simulador (`make_tiny.py`, `T=0.7`, `alpha=8.0`) | Masa de probabilidad en filas prohibidas, grupo `thai+R` (n=104) | 0,9908 -> 0,0478 (-95,2 %) |
| Simulador (`make_tiny.py`, `T=0.7`, `alpha=8.0`) | Masa de probabilidad en filas prohibidas, grupo `quote+R` (n=188) | 0,9945 -> 0,9726 (-2,2 %) |
| Simulador (`make_tiny.py`, `T=0.7`, `alpha=8.0`) | Argmax en filas prohibidas, grupo `thai+R` | 104 -> 4 |
| Simulador (`make_tiny.py`, `T=0.7`, `alpha=8.0`) | Argmax en filas prohibidas, grupo `quote+R` | 188 -> 186 |
| Srida v1.1 (84.884 filas editadas) | Criterio: reduccion de fugas >= 50 % y perdida <= 2 % en respuestas solicitadas | No superado en ninguna configuracion |

## Requisitos de hardware

- **Inferencia**: no aplica; el repositorio no contiene pesos de modelo y no ejecuta inferencia generativa.
- **Ejecucion de los scripts**: CPU unicamente. Python 3.9 o superior con `gguf` y `numpy`; el quickstart se ejecuta en aproximadamente 3 segundos (probado con Python 3.12, `gguf` 0.19.0 y `numpy` 2.5.5).
- **Memoria**: el simulador usa vocabulario de 512 tokens y hidden size 64, por lo que cabe en cualquier equipo. El ajuste sobre un modelo real (Srida v1.1, derivado de Qwen4-35B-A3B, 84.884 filas editadas) requiere cargar los estados ocultos y el head, cuyo consumo no se detalla en la informacion disponible.
- **GPU**: no se especifican GPU recomendadas; el proposito declarado del kit es precisamente evitar el uso de GPU hasta validar el enfoque en CPU.
- **Despliegue**: el LoRA GGUF generado esta pensado para cargarse en `llama.cpp` con `--lora-scaled`. No se mencionan vLLM, TGI ni Ollama.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos directamente comparables en la informacion proporcionada: el repositorio es un kit de herramientas y un estudio de resultado negativo, no un modelo con benchmarks. Como referencia del modelo objetivo del experimento:

| Aspecto | `botnick/gguf-head-edit` | Srida v1 (`botnick/Srida-v1-Qwen4-35B-TH-Uncensored`) | Qwen4-35B-A3B (base citada) |
|---|---|---|---|
| Tipo | Kit de edicion de heads GGUF | Modelo de lenguaje | Modelo de lenguaje MoE |
| Parametros | No aplica | No disponible en la informacion | 35B totales, A3B activos (segun el nombre) |
| Contexto | No aplica | No disponible | No disponible |
| Licencia | Apache-2.0 | No disponible | No disponible |
| Idiomas | Documentacion `th`, `en` | Tailandes (segun la model card) | No disponible |
| Disponibilidad | Repositorio de codigo (0,0 GB) | Publicado en Hugging Face | Referenciado como base |

## Limitaciones y advertencias

- El propio autor califica el experimento principal como **resultado negativo**: la edicion de 84.884 filas en Srida v1.1 no cumplio ninguno de los criterios fijados (reduccion de fugas >= 50 % con perdida <= 2 % en respuestas solicitadas).
- El ejemplo del simulador es un caso sintetico construido para ser separable; el autor advierte explicitamente de que los modelos reales no siempre presentan esa separacion entre contextos erroneos y contextos legitimos.
- La edicion de rango 1 actua solo sobre la proyeccion de salida; no corrige causas mas profundas de las fugas de idioma en las capas intermedias.
- No es un modelo: no se puede usar para generar texto, razonar, hacer tool calling ni atender peticiones de agentes.
- La documentacion principal esta en tailandes; existe una version en ingles (`README.en.md`), pero no en castellano.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de uso comunitario ni mantenimiento externo.
- Aunque la licencia es Apache-2.0 (permisiva para uso comercial), los modelos sobre los que se apliquen las herramientas pueden tener licencias propias que restrinjan su uso; el kit no otorga derechos sobre esos pesos.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo objetivo en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/botnick/gguf-head-edit
- README en ingles: https://huggingface.co/botnick/gguf-head-edit/blob/main/README.en.md
- Licencia: https://huggingface.co/botnick/gguf-head-edit/blob/main/LICENSE
- Resultado del experimento Srida v1.1: https://huggingface.co/botnick/gguf-head-edit/blob/main/srida/RESULT.md
- Modelo base Srida v1: https://huggingface.co/botnick/Srida-v1-Qwen4-35B-TH-Uncensored
- Sitio del proyecto: https://srida.ai
