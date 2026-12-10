# Avdpro/Qwen4-35B-A3B-SC117-MLX-Patch

## Resumen

Qwen4-35B-A3B-SC117-MLX-Patch es un parche opcional en formato MLX publicado por el usuario Avdpro para adaptar un snapshot concreto de la familia Qwen4, en su variante de 35 000 millones de parámetros totales con 3000 millones activos (MoE, segun la nomenclatura A3B). No es un modelo completo: el repositorio no contiene los pesos base y requiere el snapshot exacto `b2ba2a33a33b9885ec2795ad418bcf54735499d1` del checkpoint base Qwen4 oQ4e+MTP para funcionar.

El parche se ha convertido desde el repositorio GGUF de SC117 (una variante "abliterated" del modelo, es decir, con las capas de rechazo eliminadas), y su funcionamiento se basa en una fusión en memoria durante la ejecución: desquantiza y requantiza los modulos afectados en tiempo de ejecución. El autor advierte explicitamente de que no se trata de un modelo fusionado sin perdidas ni de una equivalencia con el modelo BF16 completo del autor original.

Su relevancia es limitada y muy especifica: sirve para ejecutar el modelo base en Apple Silicon mediante MLX con un ajuste concreto, dentro del ecosistema AI2Apps Qwen4 Package, sin necesidad de Torch ni de conversion en linea. No hay pipeline declarado, cero descargas y cero likes en el momento de la consulta, y la model card es minima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer con mezcla de expertos (MoE), segun la nomenclatura del nombre (A3B); detalles no disponibles |
| Parametros totales | 35 000 millones (35B, segun el nombre del repositorio) |
| Parametros activos | 3000 millones (3B, segun el sufijo A3B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e (cuantizacion de origen del snapshot base); el parche opera sobre modulos cuantizados y los requantiza en memoria |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptador/parche); el base de origen era GGUF UD (Unsloth Dynamic) |
| Tamano del repositorio | 0.1 GB (no incluye el checkpoint base) |
| Libreria | mlx |
| Snapshot base requerido | `b2ba2a33a33b9885ec2795ad418bcf54735499d1` (Qwen4 oQ4e+MTP) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Por el nombre del repositorio se deduce una arquitectura de mezcla de expertos con 35B parametros totales y 3B activos por token, pero no se especifican el numero de expertos, la estrategia de enrutamiento ni la composicion de capas. El snapshot base emplea la variante de cuantizacion oQ4e con MTP (multi-token prediction), segun la referencia del autor.

El parche en si no es un modelo entrenado: es un adaptador de conversion generado a partir del repositorio GGUF de SC117 (`Qwen4-35B-A3B-abliterated-UD-GGUF`), que a su vez es una variante "abliterated" del modelo original, es decir, con el comportamiento de rechazo modificado. La conversion a MLX se realiza mediante una fusion en memoria que desquantiza y requantiza los modulos afectados en tiempo de ejecucion, lo que implica perdida de precision respecto al modelo BF16 original. No hay datos sobre tokens de entrenamiento, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base Qwen4, sin detalle en la model card.
- Codigo y matematicas: presumiblemente soportadas por el modelo base, aunque no se documentan en este repositorio.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el campo de idiomas no esta declarado.
- Capacidades especiales: el snapshot base incorpora MTP (multi-token prediction); la variante de origen es "abliterated", lo que altera el comportamiento de rechazo respecto al modelo original.
- Ejecucion en Apple Silicon mediante MLX, a traves del AI2Apps Qwen4 Package, sin Torch.

## Casos de uso

- Pruebas de inferencia en Apple Silicon: el parche permite ejecutar el modelo base Qwen4 35B-A3B en equipos con chip de Apple mediante MLX, usando el paquete AI2Apps Qwen4, sin necesidad de convertir pesos con Torch.
- Evaluacion de variantes abliterated: util para investigadores que quieran medir el efecto de la eliminacion de capas de rechazo sobre el comportamiento del modelo en un entorno MLX controlado.
- Reproducibilidad de experimentos: al fijar un snapshot base exacto, permite reproducir una configuracion concreta de cuantizacion oQ4e+MTP en macOS.
- Desarrollo de pipelines locales sin GPU dedicada: adecuado para prototipos que requieran un MoE de 35B con solo 3B activos en hardware de consumo Apple, siempre que se disponga del checkpoint base.
- Comparacion de tecnicas de cuantizacion: sirve para estudiar la perdida de calidad de la fusion en memoria frente al modelo BF16 original, tal como advierte el autor.
- Integracion en herramientas del ecosistema AI2Apps: el autor indica que se usa a traves del Qwen4 Package, por lo que encaja en flujos de trabajo ya montados sobre ese paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada: no disponible de forma explicita; un MoE de 35B en cuantizacion de 4 bits requiere del orden de 18-20 GB solo para pesos, mas overhead de contexto y de la fusion en memoria, por lo que se necesita un equipo Apple con memoria unificada alta (32 GB o mas como minimo prudente).
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M1, M2, M3, M4); no es compatible de forma nativa con CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no aplica a RTX 4090 ni A100 sin conversion previa a otro formato.
- Opciones de despliegue: MLX y el AI2Apps Qwen4 Package; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este parche.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SC117-MLX-Patch (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX (parche) | Requiere snapshot base exacto |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (origen) | 35B totales / 3B activos | no disponible | no disponible | GGUF UD | Publico en Hugging Face |
| Modelo base Qwen4 oQ4e+MTP | 35B totales / 3B activos | no disponible | no disponible | oQ4e+MTP | Snapshot referenciado por hash |
| Otras variantes Qwen4 de la familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el checkpoint base exacto `b2ba2a33a33b9885ec2795ad418bcf54735499d1`, el parche no funciona.
- La fusion en memoria no es sin perdidas: el autor advierte que no equivale al modelo BF16 completo ni garantiza los mismos resultados.
- Variante abliterated: la eliminacion de capas de rechazo puede aumentar la probabilidad de respuestas inapropiadas o daninas; requiere filtros externos en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; aplica el riesgo general de los modelos de lenguaje.
- Idiomas y contexto no declarados: no se puede garantizar soporte multilingue ni una ventana de contexto concreta.
- Ecosistema restringido: solo MLX y el AI2Apps Qwen4 Package; no hay soporte documentado para vLLM, TGI u Ollama.
- Madurez baja: cero descargas y cero likes, repositorio de 0.1 GB, creado y actualizado el mismo dia; sin senales de validacion por la comunidad.
- Licencia Apache 2.0 declarada para el parche, pero la licencia y condiciones del modelo base y del repositorio de origen deben verificarse por separado antes de un uso comercial.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad.

## Enlaces

- Repositorio del parche: https://huggingface.co/Avdpro/Qwen4-35B-A3B-SC117-MLX-Patch
- Repositorio de origen (GGUF): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/tree/57285de72954480f6d2a9016670fc8376ce8c4ab
- Snapshot base requerido (referencia por hash): `b2ba2a33a33b9885ec2795ad418bcf54735499d1`
- AI2Apps Qwen4 Package: no disponible (enlace no incluido en la model card)
