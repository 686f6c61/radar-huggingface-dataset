# BudgetAny/BudgetPix-Iris-3B-Turbo

## Resumen

BudgetPix-Iris-3B-Turbo es un modelo de generacion de imagenes texto-a-imagen de 3.026 millones de parametros desarrollado por la comunidad BudgetAny, que aplica la tecnica BudgetPix de tokenizacion adaptativa al computo sobre el modelo base speridlabs/iris-3b (variante Turbo de 4 pasos sin guidance) para generar imagenes de 1024 x 1024 directamente en espacio de pixeles. La innovacion central es que un unico checkpoint sirve para cualquier presupuesto de tokens: en inferencia se elige cuantos tokens procesa el transformer de difusion, y un mapa de detalle basado en entropia fusiona primero las regiones planas en tokens gruesos y asigna los tokens finos a las zonas con mas detalle.

El modelo no es una release oficial ni de BudgetPix ni de Iris-3B, sino una reimplementacion open source de la comunidad (BudgetAny) del paper de Kara et al. (2026). El transformer se distribuye integro en un unico safetensors en bf16 (pesos EMA del paso 20.000), mientras que el codificador de texto (Qwen/Qwen3-VL-4B-Instruct) y los pesos oficiales de Iris-3B Turbo para la primera pasada se descargan del Hub al primer uso.

Su relevancia radica en el control de coste computacional sin reentrenar: permite bajar de la rejilla densa de 4.096 tokens a 2.048 o 1.024 en las pasadas 2 a 4, reduciendo el computo manteniendo los mismos pesos, algo util para despliegues con presupuesto de GPU limitado o para servir distintos niveles de calidad desde un solo artefacto de 6,05 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion en espacio de pixeles (pixel-space diffusion) con tokenizacion adaptativa al computo (BudgetPix) sobre Iris-3B Turbo |
| Parametros totales | 3.026 M (3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como contexto de texto; rejilla densa de 4.096 tokens para 1024 x 1024 px |
| Tipos de cuantizacion | bf16 (pesos publicados; no se documentan otras cuantizaciones) |
| Idiomas soportados | No disponibles (las prompts se codifican con Qwen/Qwen3-VL-4B-Instruct) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (budgetpix_iris_turbo_1024.safetensors, 6,05 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de difusion que opera directamente en espacio de pixeles (sin VAE de por medio) sobre una rejilla densa de 4.096 tokens para 1024 x 1024. Es un fine-tune de speridlabs/iris-3b, la variante Turbo de 4 pasos sin guidance, al que se aplica el metodo BudgetPix de tokenizacion adaptativa al computo: un mapa de detalle basado en entropia decide, segun el presupuesto elegido, que regiones se agrupan en tokens gruesos (16, 32, 64 o 128 px segun el nivel) y cuales conservan tokens finos. Los mismos pesos sirven para todos los presupuestos.

En el esquema de inferencia, la primera de las cuatro pasadas se ejecuta con los pesos oficiales de Iris-3B Turbo sobre los 4.096 tokens densos, y las tres pasadas restantes usan los pesos de este repositorio a presupuesto reducido. Existe una opcion (`--own_first_pass`) para hacer tambien la primera pasada con estos pesos, mas rapida pero con riesgo de duplicar formas. El checkpoint publicado corresponde a los pesos EMA del paso 20.000 en bf16. El codificador de texto es Qwen/Qwen3-VL-4B-Instruct. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de imagenes texto-a-imagen a 1024 x 1024 en espacio de pixeles.
- Control del presupuesto de computo en inferencia: se elige el numero de tokens de las pasadas 2 a 4 (4.096 denso, 2.048 recomendado para caras pequenas y detalle muy denso, 1.024 para escenas simples).
- Difusion en 4 pasos sin guidance (heredada de Iris-3B Turbo).
- Modo de depuracion visual (`--layout`) que guarda cada imagen con la rejilla de tokens superpuesta, codificada por tamano (verde 16 px, amarillo 32 px, azul 64 px, morado 128 px).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Generacion de imagenes en produccion con presupuesto de GPU ajustado: fijando `--budget 1024` o `2048` en las pasadas 2 a 4 se reduce el computo por imagen reutilizando el mismo checkpoint de 6,05 GB.
- Servicio multi-nivel de calidad desde un unico artefacto: atender peticiones de baja calidad con presupuestos bajos y peticiones con detalle fino (caras pequenas, texturas densas) con `--budget 2048` o `4096`, sin desplegar modelos distintos.
- Prototipado visual rapido para diseno de producto o ilustracion: iterar prompts como los ejemplos de la model card (esculturas de cristal, escenas cinematograficas) con difusion de 4 pasos y presupuestos bajos.
- Investigacion sobre tokenizacion adaptativa: la opcion `--layout` evita visualizar que regiones reciben tokens gruesos o finos, lo que permite analizar el comportamiento del mapa de entropia a distintos presupuestos.
- Evaluacion comparativa de coste-calidad: lanzar el mismo prompt con varios presupuestos en una sola ejecucion (el parametro `--budget` admite varios valores) para medir la perdida de fidelidad al reducir el computo.
- Generacion de fondos y escenas simples en entornos sin GPU de gran VRAM: al reducir tokens en las pasadas 2 a 4, el coste de memoria y tiempo de esas pasadas baja respecto a la rejilla densa.
- Generacion de imagenes artisticas con iluminacion volumetrica y reflejos: la difusion en pixel space con 4 pasos sin guidance es adecuada para renders y efectos de causticas descritos en los ejemplos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El checkpoint del transformer ocupa 6,05 GB en bf16; a eso se suma el codificador de texto Qwen/Qwen3-VL-4B-Instruct y los pesos de Iris-3B Turbo para la primera pasada, que se descargan del Hub al primer uso. No se documenta la VRAM total estimada.
- Al no publicarse cifras de VRAM, GPU recomendadas ni latencias, no es posible concretar modelos concretos (A100, H100, RTX 4090) ni confirmar encaje en GPU de consumo.
- Opciones de despliegue documentadas: el script propio `sample.py` del repositorio, que requiere instalar la dependencia oficial de codigo `git+https://github.com/speridlabs/iris-3b@13fcf6a4f7fcb36561eac3daa5ad30d0b0a1822e` y el `requirements.txt` del repo. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / rejilla | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BudgetPix-Iris-3B-Turbo | 3.026 M | 4.096 tokens densos (1024 x 1024 px), presupuesto configurable | Sin benchmarks publicados | Apache 2.0 | Hugging Face (BudgetAny) |
| speridlabs/iris-3b (Iris-3B Turbo) | No disponible en la informacion | No disponible | No disponible | Apache 2.0 (segun la model card de este repo) | Hugging Face |
| BudgetPix (metodo original, Kara et al. 2026) | No disponible | No disponible | No disponible | No disponible | Paper arXiv:2610.12307 |

No se dispone de datos de otros modelos comparables de texto-a-imagen de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Es una reimplementacion no oficial de la comunidad: no es una release de BudgetPix ni de Iris-3B, y el propio autor lo advierte en la model card.
- Con `--own_first_pass` las formas pueden salir duplicadas; la primera pasada con los pesos oficiales de Iris-3B Turbo es la configuracion segura.
- El presupuesto bajo degrada el detalle: se recomienda 2.048 o mas tokens para caras pequenas y detalle muy denso, y 1.024 solo para escenas simples.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- Idiomas soportados no disponibles: el comportamiento multilingue de las prompts depende del codificador Qwen/Qwen3-VL-4B-Instruct y no esta documentado para este modelo.
- La licencia Apache 2.0 es la misma que la de Iris-3B; el repositorio incluye un fichero NOTICE con los cambios realizados.
- Depende de descargar del Hub el codificador de texto y los pesos de Iris-3B Turbo, por lo que el despliegue no es completamente autocontenido.
- El modelo tiene 0 descargas y 0 likes en el momento de redactar la ficha, y el checkpoint es un unico paso de entrenamiento (EMA del paso 20.000); no hay evidencia publicada de validacion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BudgetAny/BudgetPix-Iris-3B-Turbo
- Pagina del proyecto: https://budgetany.github.io/budgetpix/
- Codigo del modelo: https://huggingface.co/BudgetAny/BudgetPix-Iris-3B-Turbo/blob/main/budgetpix_iris.py
- Paper: https://arxiv.org/abs/2610.12307
- Organizacion BudgetAny: https://huggingface.co/BudgetAny
- Modelo base: https://huggingface.co/speridlabs/iris-3b
- Repositorio de Iris-3B: https://github.com/speridlabs/iris-3b
- Repositorio de APT: https://github.com/rccchoudhury/apt
