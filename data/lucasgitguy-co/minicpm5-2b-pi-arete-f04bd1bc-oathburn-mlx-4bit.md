# Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-oathburn-MLX-4bit

## Resumen

MiniCPM5-2B-Pi-Arete-f04bd1bc-oathburn-MLX-4bit es una version cuantizada a 4 bits en formato MLX de un fine-tune del modelo MiniCPM5-2B, publicado por el usuario Lucasgitguy-co. El modelo base ha sido modificado mediante tecnicas de "abliteration" y una herramienta llamada Oathburn para reducir el numero de rechazos (refusals) que el modelo produce ante ciertas peticiones. Se trata, por tanto, de un modelo orientado a generacion de texto sin filtros de censura, con etiquetas explicitas de "uncensored", "decensored" y "abliterated".

La relevancia de esta ficha es limitada: el repositorio tiene 0 descargas y 0 likes, y la model card no aporta datos sobre arquitectura, contexto, entrenamiento ni benchmarks. La informacion disponible se limita a metadatos de Hugging Face, la licencia Apache 2.0, el idioma (ingles) y el proceso de conversion a MLX 4-bit con mlx-lm 0.32.2 (group size 64). El tamano del repo es de 1,4 GB, aunque el recuento de parametros no esta verificado y no debe inferirse de el.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta "llama" en los tags; no confirmado) |
| Parametros totales | no disponible (el nombre sugiere 2B, pero el recuento no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (group size 64) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo base ni sobre su proceso de entrenamiento en la informacion disponible. Los tags indican "llama" y "minicpm5", lo que sugiere que deriva de un modelo de la familia MiniCPM5 con arquitectura tipo transformer, pero no hay confirmacion en la model card.

Lo unico documentado es el proceso de modificacion: el modelo base (MiniCPM5-2B-Pi-Arete-f04bd1bc) fue sometido a un proceso de "oathburn" que, segun la card, elimina aproximadamente la mitad de los rechazos restantes. Posteriormente se convirtio a 4 bits con mlx-lm 0.32.2 mediante el comando `mlx_lm convert -q --q-bits 4` con group size 64. No se detalla el dataset de entrenamiento, el numero de tokens, ni si hubo RLHF, DPO o fine-tuning supervisado.

## Capacidades

- Generacion de texto conversacional (pipeline: text-generation, tag "conversational").
- Modelo modificado para reducir rechazos ante peticiones que un modelo alineado rechazaria (etiquetas "abliterated", "uncensored", "decensored").
- Soporte de modo thinking mediante configuracion de plantilla de chat (`enable_thinking`), segun el ejemplo de la model card.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Generacion de texto creativo sin filtros: el modelo permite explorar respuestas que un modelo alineado rechazaria, util en investigacion sobre comportamiento de modelos y estudios de seguridad.
- Experimentacion local en Apple Silicon: al estar en formato MLX 4-bit, se puede ejecutar en Macs con memoria unificada mediante `mlx-lm`, lo que facilita pruebas rapidas en portatiles.
- Evaluacion de tecnicas de abliteration: sirve como caso de estudio para comparar el comportamiento de un modelo antes y despues del proceso Oathburn.
- Prototipado de chatbots conversacionales en ingles: el tag "conversational" y la plantilla de chat permiten integrarlo en demos de dialogo multi-turno.
- Investigacion academica sobre sesgos y seguridad: util para analizar como la eliminacion de rechazos afecta a la calidad y seguridad de las respuestas.
- Pruebas de cuantizacion: permite comparar el rendimiento del modelo en 4-bit MLX frente a la version bf16 del modelo base referenciada en la card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los numeros del modelo base corresponden a la version bf16 y no a esta cuantizacion 4-bit.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El tamano del repo es de 1,4 GB, lo que da una referencia aproximada del espacio en disco de los pesos en 4-bit, pero no debe tomarse como requisito de VRAM confirmado.
- GPU recomendadas: no disponible. El formato MLX esta disenado para Apple Silicon (memoria unificada), no para GPU NVIDIA.
- Cabe en consumer GPU: no aplica directamente; requiere hardware Apple Silicon con memoria unificada suficiente para cargar los pesos y el contexto.
- Opciones de despliegue: `mlx-lm` (libreria principal, segun la card). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion.

## Limitaciones y advertencias

- Modelo "uncensored" y "abliterated": la eliminacion de rechazos puede aumentar el riesgo de generar contenido danino, ofensivo o ilegal. No es recomendable su uso en produccion sin filtros adicionales.
- Riesgo de alucinacion: no evaluado; al ser un modelo de 2B (segun el nombre, no verificado) y cuantizado a 4-bit, es esperable una calidad inferior a modelos mayores.
- Idioma: solo ingles; no hay soporte documentado de castellano.
- Contexto: no disponible; no se puede planificar su uso en tareas que requieran ventanas largas.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y sus modificaciones pueden tener implicaciones legales o eticas segun el uso.
- Repositorio sin validacion comunitaria: 0 descargas y 0 likes; no hay evidencia de uso en produccion ni de calidad verificada.
- La cuantizacion 4-bit puede degradar la calidad respecto al modelo bf16 original.

## Enlaces

- Hugging Face: https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-oathburn-MLX-4bit
- Modelo base (oathburn): https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc-oathburn
- Modelo base (sin oathburn): https://huggingface.co/Lucasgitguy-co/MiniCPM5-2B-Pi-Arete-f04bd1bc
- Herramienta Oathburn: https://github.com/Oathbreaker-AI/oathburn
