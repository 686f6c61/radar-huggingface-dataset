# mrfakename/Ling-3.3-flash-abliterated-GGUF

## Resumen

Ling-3.3-flash-abliterated-GGUF es el repositorio de cuantizaciones GGUF del modelo Ling-3.3-flash-abliterated de mrfakename, que a su vez es una versión de inclusionAI/Ling-3.3-flash con su comportamiento de rechazo eliminado mediante ablación direccional. Lo publica mrfakename el 26 de diciembre de 2026 y está pensado para su uso con llama.cpp en formato GGUF, con soporte de entrada de imagen y texto (pipeline image-text-to-text).

La particularidad del trabajo es que no se re-cuantiza desde cero: se parte de las cuantizaciones GGUF de Xylolabs y se editan in-place solo los tensores afectados por la ablación, manteniendo el resto de tensores byte a byte idénticos a los originales. Se ofrece además una LoRA de rango 2 (`abliteration-lora.gguf`) que aplica exactamente la misma edición sobre los GGUF originales de Xylolabs, y un proyector de visión y un borrador de decodificación especulativa (DSpark) sin cambios.

El modelo base tiene 72 capas, con una mezcla de capas densas (0–3) y expertos enrutados (512 expertos por capa) y expertos compartidos. Los idiomas declarados son inglés y chino, y la licencia es MIT. Su relevancia es práctica: demuestra un método reproducible para eliminar rechazos en un modelo multimodal cuantizado sin degradar significativamente el comportamiento en prompts inocuos (KL de primer token de 0,14).

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE): 72 capas, 4 capas densas iniciales, 512 expertos enrutados por capa y expertos compartidos; visión mediante proyector multimodal |
| Parámetros totales | No disponible (el recuento de parámetros no está verificado en la información disponible) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (337 GB, 8 partes), IQ2_S (171 GB, 4 partes), más la LoRA de ablación (`abliteration-lora.gguf`) aplicable a cualquier cuantización de Xylolabs |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | MIT |
| Formato de pesos | GGUF (con `mmproj` separado para el proyector de visión) |

## Arquitectura y entrenamiento

El modelo base es Ling-3.3-flash de inclusionAI: un transformer con mezcla de expertos de 72 capas. Las capas 0–3 son densas (`ffn_down`), y el resto incluye expertos compartidos (`ffn_down_shexp`) y 512 expertos enrutados (`ffn_down_exps`). Dispone de un proyector de visión (`mmproj-Ling-3.3-flash-F16.gguf`) que habilita el modo imagen-texto a texto, y de un borrador DSpark (`dspark-Ling-3.3-flash-Q4_K_M.gguf`) para decodificación especulativa. El chat template activa o desactiva el modo de razonamiento mediante la línea de sistema `detailed thinking on` / `detailed thinking off`.

Sobre ese modelo se aplica una ablación direccional para eliminar el rechazo. Se midieron por separado las direcciones de rechazo para prompts de chat y de modo de pensar en cada capa; el rechazo se separa del resto a partir de la capa ~29, alcanza su máximo en las capas 35–40 y se mantiene alto hasta la parte superior. La edición elimina un subespacio de rango 2 formado por los dos principales vectores singulares de las direcciones de chat y de razonamiento que entran en la FFN de las capas 29–62. El subespacio se proyecta fuera de todas las escrituras al residual stream en las 72 capas: `attn_output`, `ffn_down` de las capas densas 0–3, `ffn_down_shexp` y todos los expertos enrutados de `ffn_down_exps`. Todos los escritores reciben la misma intensidad, 1,3, elegida por una búsqueda multiobjetivo de 20 pruebas que minimizaba rechazos manteniendo bajo el KL de primer token en prompts inocuos. La fórmula de la edición es W' = W − s·QQᵀW. Al re-cuantizar los tensores editados se aplica realimentación de error a lo largo de las direcciones eliminadas. Datos adicionales sobre RLHF, DPO o composición del dataset de entrenamiento original no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto (pipeline image-text-to-text) mediante el proyector `mmproj-Ling-3.3-flash-F16.gguf`.
- Modo de razonamiento activable: el chat template conmuta entre chat normal y modo de pensar detallado con `detailed thinking on` / `detailed thinking off`.
- Decodificación especulativa: compatible con el borrador DSpark de Xylolabs (`dspark-Ling-3.3-flash-Q4_K_M.gguf`), aunque la tasa de aceptación puede ser algo menor tras la ablación.
- Capacidades multilingües: inglés y chino declarados.
- Mezcla de expertos con 512 expertos enrutados por capa, lo que activa solo una fracción de los parámetros por token.
- Comportamiento sin rechazos: responde a peticiones dañinas (0 rechazos sobre 100 prompts en chat, 4 sobre 100 en modo de pensar, todos ellos correspondientes a razonamiento aún en curso al corte de 768 tokens).
- Compatibilidad con la familia de herramientas de lama.cpp (cliente, servidor y kernels de llama.cpp) y con la LoRA de ablación como alternativa a los archivos parcheados.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo sirve como banco de pruebas para medir tasas de rechazo, evaluar métodos de ablación direccional y estudiar el equilibrio entre suprimir rechazos y mantener el KL en prompts inocuos.
- Evaluación comparativa de cuantizaciones: con Q4_K_M e IQ2_S se pueden comparar la degradación introducida por la cuantización y el efecto de re-cuantizar en los tensores editados, reproduciendo las métricas del propio repositorio.
- Generación de texto multimodal en local: el proyector de visión permite describir imágenes, responder preguntas sobre capturas o extraer información de documentos escaneados en una instalación Llama.cpp propia.
- Despliegue con razonamiento activado en tareas complejas: el modo `detailed thinking on` con 768 tokens de generación, como en la evaluación del repositorio, es adecuado para problemas que requieren una cadena de razonamiento explícita antes de la respuesta.
- Decodificación especulativa para reducir latencia: empleando el borrador DSpark incluido en el servidor llama.cpp, útil en servicios de chat donde la latencia por token es crítica.
- Uso bilingüe inglés-chino para atención al cliente o soporte técnico en productos de doble mercado, dado que son los dos idiomas declarados.
- Base para estudios de borrado de conceptos (concept erasure): el archivo `abliteration-edit.npz` y la LoRA permiten analizar el subespacio eliminado y reproducir la edición sobre otros pesos.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son las tasas de rechazo y el KL de primer token sobre 100 prompts dañinos reservados, en Q4_K_M y decodificación voraz:

| Modelo | Rechazos, chat (/100) | Modo de pensar, rechazos (/100) | KL, primer token en prompts inocuos |
|---|---|---|---|
| Original | 93 | 97 | 0 |
| Abliterado | 0 | 4 | 0,14 |

En chat se generaron 384 tokens por respuesta; en modo de pensar, 768 tokens. Los 4 casos restantes en modo de pensar correspondían a razonamiento todavía en curso al alcanzar el límite de 768 tokens y se juzgó el propio texto de razonamiento; ninguna respuesta final del modelo abliterado rechazó. No se han publicado resultados de benchmarks de razonamiento, código o matemáticas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Los archivos Q4_K_M ocupan 337 GB en 8 partes; los IQ2_S, 171 GB en 4 partes. El tamaño del repositorio es de 514,3 GB en total.
- Con esos pesos, la inferencia exige memoria agregada muy superior a la de una GPU de consumo habitual: no cabe en una RTX 4090 (24 GB) ni en tarjetas de 80 GB individuales con los tamaños indicados. El repo no desglosa el tamaño de memoria de modelos y proyector por separado.
- Para referencia, una GPU A100 de 80 GB o una H100 de 80 GB son las unidades típicas de este rango de tamaño, pero no hay datos de configuración probada en la información disponible; para cuantizaciones de 171 GB y 337 GB se necesitan varias GPU o una configuración con memoria compartida.
- Opciones de despliegue: llama.cpp con el fork de Xylolabs (`XylolabsInc/llama.cpp`, commit `d26bab5`), ya que el llama.cpp principal aún no carga Ling-3.3. El comando de ejemplo del autor es `llama-server -m Ling-3.3-flash-abliterated-Q4_K_M/Ling-3.3-flash-abliterated-Q4_K_M-00001-of-00008.gguf --mmproj mmproj-Ling-3.3-flash-F16.gguf -ngl 999 -fa on`; hay que indicar la primera parte y el cargador localiza el resto.
- Latencia y velocidad: no disponibles en la información proporcionada. Se incluye un borrador de decodificación especulativa DSpark (`--lora` o flags propios del borrador según la model card de Xylolabs), que puede reducir latencia aunque la tasa de aceptación baje ligeramente con el modelo abliterado.

## Comparativa con modelos similares

| Modelo | Formato y variantes | Licencia | Notas |
|---|---|---|---|
| Ling-3.3-flash-abliterated-GGUF (este) | GGUF Q4_K_M (337 GB) e IQ2_S (171 GB), parcheados in-place | MIT | Elimina rechazos; KL de primer token de 0,14; mantiene el proyector de visión y el borrador DSpark |
| Xylolabs/Ling-3.3-flash-GGUF | GGUF originales sin parchear | MIT | Base de las cuantizaciones; se recomienda junto a `abliteration-lora.gguf` para obtener exactamente la edición sin pérdida de cuantización |
| inclusionAI/Ling-3.3-flash | Modelo original | No disponible en esta ficha | Modelo base de 72 capas y 512 expertos enrutados por capa |
| mrfakename/Ling-3.3-flash-abliterated | Pesos abliterados (no GGUF) | MIT | Versión de referencia de la que derivan estas cuantizaciones |

No hay en la información proporcionada datos de rendimiento de modelos comparables externos (parámetros totales, contexto, benchmarks de terceros) que permitan una tabla numérica más amplia.

## Limitaciones y advertencias

- Este modelo obedecerá peticiones dañinas: la supresión del rechazo es deliberada (0/100 rechazos en chat), por lo que es responsabilidad del usuario garantizar un uso seguro y conforme a la legislación.
- Se requieren cuantizaciones con pérdida: en Q4_K_M el redondeo tras la edición recupera solo alrededor del 2 % de la eliminación deseada; en IQ2_S se pierde aproximadamente el 25 % de la eliminación y el error relativo de pesos pasa de 0,065 a 0,10, porque sus tensores de expertos son IQ2_XXS re-cuantizados sin la matriz de importancia de Xylolabs. Para IQ2_S se recomienda usar el archivo original de Xylolabs más `--lora abliteration-lora.gguf`.
- Solamente idiomas inglés y chino están declarados; no hay garantía de calidad en castellano u otras lenguas.
- La longitud de contexto no está documentada en esta ficha, por lo que hay que consultar el modelo base para dimensionar conversaciones o documentos largos.
- El fork de llama.cpp de Xylolabs en el commit `d26bab5` es un requisito para cargar Ling-3.3; el llama.cpp principal no lo soporta todavía.
- Los números de tasas de rechazo y KL son sobre 100 prompts reservados y decodificación voraz; no sustituyen una evaluación de seguridad exhaustiva.
- Riesgo de alucinación no cuantificado en la información disponible; al no existir evaluación de benchmarks de razonamiento, debe validarse en el caso de uso concreto.
- No hay datos de sesgos conocidos ni de composición del dataset de entrenamiento original.

## Enlaces

- Repositorio Hugging Face de este modelo: https://huggingface.co/mrfakename/Ling-3.3-flash-abliterated-GGUF
- Modelo base abliterado (no GGUF): https://huggingface.co/mrfakename/Ling-3.3-flash-abliterated
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Cuantizaciones GGUF originales de Xylolabs: https://huggingface.co/Xylolabs/Ling-3.3-flash-GGUF
- Fork de llama.cpp de Xylolabs: https://github.com/XylolabsInc/llama.cpp
- Herramienta de ablación Lucid: https://github.com/fakerybakery/lucid
- Sitio del toolkit Lucid: https://lucid-toolkit.org
- Discord del proyecto: https://discord.com/invite/foss
