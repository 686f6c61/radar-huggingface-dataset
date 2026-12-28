# BudgetAny/BudgetPix-Iris-3B-Turbo

## Resumen

BudgetPix-Iris-3B-Turbo es un modelo de generación texto-a-imagen en espacio de píxeles, de 3.026 millones de parámetros, desarrollado por la comunidad BudgetAny como reimplementación no oficial del método BudgetPix (Kara et al., 2026) sobre los pesos released de Iris-3B Turbo de Speridlabs. Genera imágenes de 1024 x 1024 píxeles en cuatro pasos de difusión sin guidance, y su rasgo diferenciador es la tokenización adaptativa al cómputo: en inferencia se elige cuántos tokens procesa el transformer de difusión, desde la rejilla densa de 4.096 tokens hasta 409 tokens.

La relevancia práctica del modelo es que un único checkpoint sirve para cualquier presupuesto de tokens, algo poco habitual en modelos de difusión. La primera de las cuatro pasadas se ejecuta siempre con los pesos originales de Iris-3B Turbo; las tres restantes usan los pesos de este repositorio, donde un mapa de detalle basado en entropía fusiona primero las regiones más planas en tokens gruesos y reserva los tokens finos para las zonas con más detalle.

Publicado el 25 de diciembre de 2026, el modelo se distribuye en un único fichero safetensors de 6,05 GB en bf16 con pesos EMA del paso 20.000, y utiliza Qwen3-VL-4B-Instruct como codificador de texto, que se descarga aparte del Hub. No dispone de resultados de benchmarks publicados en la información disponible.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de difusión en espacio de píxeles con tokenización adaptativa al cómputo (BudgetPix); primera pasada con pesos de Iris-3B Turbo (3 bloques iniciales y 6 finales sobre 4.096 tokens, 15 bloques intermedios sobre medias de 2 x 2 tokens) |
| Parámetros totales | 3.026 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje); rejilla densa de 4.096 tokens a 1024 x 1024 |
| Tipos de cuantización | No disponible (pesos publicados en bf16; el resto de esquemas no se documentan) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, EMA del paso 20.000, 6,05 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusión que opera directamente en espacio de píxeles con 4 pasos de inferencia y sin guidance (herencia de Iris-3B Turbo). La innovación central es la tokenización adaptativa de BudgetPix: un mapa de detalle basado en entropía decide, en cada presupuesto, qué regiones de la imagen se representan con tokens gruesos y cuáles con tokens finos. La primera pasada, que fija la escena, siempre usa los pesos originales de Iris-3B Turbo con 4.096 tokens en todos los bloques exteriores; las pasadas 2 a 4 usan los pesos de este repositorio y respetan el presupuesto elegido por el usuario.

El entrenamiento consiste en un fine-tune con la tokenización computacionalmente adaptativa de BudgetPix sobre Iris-3B Turbo; los pesos publicados son los EMA del paso 20.000. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de alineación como RLHF o DPO. El codificador de texto es Qwen3-VL-4B-Instruct, y se requiere replicar las medias 2 x 2 de tokens en los bloques 4 a 18 de la primera pasada.

## Capacidades

- Generación texto-a-imagen a 1024 x 1024 en espacio de píxeles con 4 pasos de difusión sin guidance.
- Control del presupuesto de cómputo por imagen: 4.096 tokens (denso, 1,1x de velocidad), 2.047 (50 %, 1,6x), 1.024 (25 %, 2,1x) y 409 (10 %, 2,5x), con un único checkpoint.
- Renderizado de texto legible en la imagen (carteles, letreros de neón, tizas, etiquetas); el autor recomienda presupuestos de 2.048 tokens o más para texto pequeño, caras pequeñas y detalle muy denso.
- Modo `--layout` para visualizar el mapa de tokens sobre la imagen generada (verde 16 px, amarillo 32 px, azul 64 px, morado 128 px).
- Modo `--fast` para compilar las pasadas, con un coste inicial de unos dos minutos por presupuesto.
- Modo `--full_first_pass` para ejecutar la primera pasada completa sobre 4.096 tokens (más lento).
- Modo `--released` para comparar con la versión oficial de Iris-3B Turbo.
- Generación por lotes de presupuestos en una misma llamada (`--budget` admite varios valores).
- Sin soporte documentado de tool calling, agentes, visión, audio ni bucle de razonamiento.

## Casos de uso

- Prototipado de interfaz con presupuesto de cómputo ajustado: para bocetos de producto o fondos simples, un presupuesto de 409 tokens reduce el tiempo por imagen a 0,14 s, lo que permite iterar decenas de variantes en segundos sobre una sola GPU.
- Generación de cartelería y rótulos con texto: con 2.048 tokens o más, el modelo mantiene legibilidad en menús, letreros de neón, rótulos de carretera y títulos de portada, como demuestran los ejemplos del autor.
- Renderizado interactivo de alta frecuencia en aplicaciones creativas: con 0,14-0,17 s por imagen a 1024 x 1024 en una RTX PRO 6000 Blackwell, el modelo es apto para previsualizaciones casi en tiempo real mientras se edita un prompt.
- Generación masiva de catálogo e-commerce: la diferencia de 2,5x entre el presupuesto mínimo y el denso permite producir lotes grandes de imágenes de producto con un coste energético medido y controlable por pieza.
- Comparación de calidad frente a calidad: los modos `--released` y `--full_first_pass` permiten acotar el impacto del presupuesto en una tarea concreta antes de fijar el parámetro `--budget` en producción.
- Investigación en difusión con tokenización adaptativa: el código abierto (`budgetpix_iris.py`, `budgetpix_iris_fast.py`, `sample.py`) sirve como base reproducible para experimentar con mapas de entropía y presupuestos de tokens.
- Integración en pipelines de imagen bajo demanda: el modelo se descarga con `hf download`, y el codificador de texto y los pesos de la primera pasada se resuelven desde el Hub en el primer uso, lo que simplifica el despliegue en entornos con caché local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos medidos que publica el autor son de velocidad de inferencia (una NVIDIA RTX PRO 6000 Blackwell Server Edition, una imagen a la vez, con `--fast`; codificar el prompt añade 0,02 s):

| Tokens en pasadas 2 a 4 | Tiempo por imagen | Aceleración |
|---|---|---|
| Iris-3B Turbo oficial, todos los tokens | 0,35 s | 1,0x |
| 4.096 (100 %) | 0,32 s | 1,1x |
| 2.047 (50 %) | 0,22 s | 1,6x |
| 1.024 (25 %) | 0,17 s | 2,1x |
| 409 (10 %) | 0,14 s | 2,5x |

## Requisitos de hardware

- VRAM estimada: no se especifica en la información disponible; el fichero de pesos ocupa 6,05 GB en bf16 y, además, hay que cargar el codificador de texto Qwen3-VL-4B-Instruct y los pesos de la primera pasada de Iris-3B Turbo.
- GPU recomienda del autor para las mediciones: NVIDIA RTX PRO 6000 Blackwell Server Edition, una imagen cada vez.
- Compatibilidad con GPU de consumo: no documentada en la información disponible.
- Opciones de despliegue: el autor solo publica scripts propios (`budgetpix_iris.py`, `budgetpix_iris_fast.py` y `sample.py`) sobre la librería oficial de Iris-3B, instalable con `pip install --no-deps "git+https://github.com/speridlabs/iris-3b@13fcf6a4f7fcb36561eac3daa5ad30d0b0a1822e"`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: de 0,14 s a 0,32 s por imagen de 1024 x 1024 según el presupuesto de tokens, más 0,02 s de codificación del prompt, y una penalización de compilación de unos dos minutos por presupuesto la primera vez que se usa `--fast`.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución / tokens | Pasos | Licencia | Presupuesto de tokens configurable |
|---|---|---|---|---|---|
| BudgetPix-Iris-3B-Turbo | 3.026 M | 1024 x 1024 / 409 a 4.096 tokens | 4, sin guidance | Apache 2.0 | Sí, con un mismo checkpoint |
| Iris-3B Turbo (`speridlabs/iris-3b`) | No disponible | No disponible en la información proporcionada | No disponible | No disponible | No |
| BudgetPix (Kara et al., 2026, referencia original) | No disponible | No disponible | No disponible | No disponible | Sí (método) |

No se dispone de datos suficientes para comparar rendimiento de generación (FID u otros) con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es una implementación no oficial y de comunidad, ni de BudgetPix ni de Iris-3B; el autor lo advierte explícitamente en la model card.
- Con presupuestos bajos (409, 1.024 tokens) se degradan el detalle fino, las caras pequeñas y el texto; el autor recomienda 2.048 tokens o más para estos casos.
- El modo `--fast` cambia el redondeo y altera detalles pequeños respecto a la ejecución sin compilar.
- La primera pasada se fija a 4.096 tokens en los bloques exteriores, por lo que no puede reducirse su coste (salvo que se ejecute entera con `--full_first_pass`, que es más lento).
- Riesgo de alucinación y sesgos: no se documenta evaluación alguna, ni de sesgo ni de fidelidad al prompt.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe.
- El codificador de texto Qwen3-VL-4B-Instruct y los pesos de la primera pasada se descargan del Hub en el primer uso, lo que añade dependencias de red y almacenamiento externas al repositorio.
- La licencia Apache 2.0 cubre los pesos de este repositorio, pero la librería oficial de Iris-3B y el codificador de texto tienen sus propias condiciones que conviene revisar antes de uso comercial.
- No se documentan opciones de cuantización; los pesos publicados son bf16, lo que condiciona el despliegue en hardware limitado.

## Enlaces

- Hugging Face: https://huggingface.co/BudgetAny/BudgetPix-Iris-3B-Turbo
- Página del proyecto: https://budgetany.github.io/budgetpix/
- Paper: https://arxiv.org/abs/2610.12307
- Organización BudgetAny: https://huggingface.co/BudgetAny
- Modelo base: https://huggingface.co/speridlabs/iris-3b
- Código del modelo: https://huggingface.co/BudgetAny/BudgetPix-Iris-3B-Turbo/blob/main/budgetpix_iris.py
- Librería oficial de Iris-3B: https://github.com/speridlabs/iris-3b
- Codificador de texto: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Ejemplos: https://huggingface.co/BudgetAny/BudgetPix-Iris-3B-Turbo/resolve/main/assets/menu.jpg
