# compactintelligence-ai/Terminus-1-MLX-4bit

## Resumen

Terminus-1-MLX-4bit es la version cuantizada a 4 bits en formato MLX de Terminus 1, un modelo de lenguaje de 1,57B parametros desarrollado por compactintelligence-ai y orientado a despliegue en dispositivo (on-device) sobre Apple Silicon. Su propuesta principal es cubrir idiomas indios poco representados en modelos pequenos: ingles, hindi, bengali, tamil, telugu, marathi, gujarati, kannada y malayo, con soporte adicional de hinglish.

La arquitectura, denominada spark2_5 en el codigo del autor, combina atencion completa con atencion de ventana deslizante (7 bloques de 3 capas sliding-window de 512 tokens por cada capa de atencion completa), 28 capas, hidden size 2048 y un vocabulario de 65.536 tokens. El modelo base es compactintelligence-ai/Terminus-1, del que existen tambien builds en BF16, 8 bits y GGUF.

Es relevante porque ofrece una alternativa ligera y ejecutable en CPU/Apple Silicon para tareas conversacionales multilingues en idiomas indios, con una licencia permisiva por debajo de 1M USD de ingresos anuales. El repositorio ocupa 1,0 GB y el recuento de parametros no esta verificado por la plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | spark2_5 (transformer con atencion hibrida: 7 x [3 sliding-window, 1 full attention]) |
| Parametros totales | 1,57B (segun model card; recuento de la plataforma sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; ventana deslizante de 512 tokens en las capas sliding-window |
| Tipos de cuantizacion | 4-bit (esta build); el modelo base dispone de BF16, 8-bit y GGUF |
| Idiomas soportados | en, hi, bn, ta, te, kn, ml, mr, gu (y hinglish) |
| Licencia | compact-open-model-license-v1.0 (gratuita para investigacion y uso comercial por debajo de 1M USD de ingresos anuales) |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer con atencion hibrida: 28 capas organizadas en 7 bloques de 3 capas de atencion de ventana deslizante (512 tokens) seguidas de 1 capa de atencion completa. La atencion usa 8 cabezas de consulta y 2 cabezas KV (GQA), con dimension de cabeza 256 y una puerta de salida sigmoide. El hidden size es 2048 y el vocabulario de 65.536 tokens, amplio para un modelo de este tamano y coherente con el soporte multilingue de idiomas indios.

El repositorio incluye un archivo de arquitectura personalizado (spark2_5.py) que requiere trust_remote_code. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona una plantilla de chat con un parametro enable_thinking, lo que sugiere soporte de modo de razonamiento opcional, aunque no se detallan sus caracteristicas.

## Capacidades

- Generacion de texto conversacional multilingue en ingles, hindi, bengali, tamil, telugu, marathi, gujarati, kannada y malayo, con soporte de hinglish.
- Razonamiento basico y aritmetica (la model card indica que se verifico identidad, hindi y aritmetica en la build de 4 bits).
- Plantilla de chat con opcion enable_thinking para activar o desactivar un modo de razonamiento.
- Ejecucion en CPU y Apple Silicon mediante MLX, sin necesidad de GPU dedicada.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Asistente conversacional en hindi y otros idiomas indios en aplicaciones de escritorio o moviles sobre Apple Silicon: el modelo puede integrarse con mlx-lm para responder en local sin conexion, aprovechando su soporte nativo de hi, bn, ta, te, mr, gu y kn.
- Traduccion y resumen de textos breves entre ingles e idiomas indios: su vocabulario de 65.536 tokens y el entrenamiento multilingue lo hacen adecuado para tareas de parafraseo y resumen de documentos cortos en entornos con recursos limitados.
- Prototipado de chatbots educativos en tamil, telugu o bengali: la build de 4 bits ocupa 1,0 GB y puede ejecutarse en un portatil con chip M2, lo que permite desplegar demos en aulas o entornos sin infraestructura cloud.
- Generacion de respuestas en hinglish para atencion al cliente regional: el soporte de hinglish permite conversaciones informales con usuarios de India en un unico modelo pequeno.
- Investigacion sobre cuantizacion y eficiencia en modelos multilingues pequenos: al existir builds BF16, 8-bit, 4-bit y GGUF del mismo modelo base, es util para comparar degradacion de calidad por cuantizacion.
- Evaluacion de arquitecturas de atencion hibrida: la combinacion de ventana deslizante de 512 tokens con capas de atencion completa permite estudiar el equilibrio entre coste de contexto y calidad en modelos de 1,57B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la build de 4 bits se verifico en un Apple M2 para identidad, hindi y aritmetica, sin cifras concretas.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 1,0 GB, por lo que la inferencia en 4 bits requiere aproximadamente 1-2 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1, M2, M3 y superiores) mediante MLX; tambien ejecutable en CPU.
- Cabe en hardware de consumo: si, en cualquier Mac con chip Apple Silicon y en equipos con CPU y RAM suficiente.
- Opciones de despliegue: mlx-lm (version 0.32.2 recomendada por el autor), Ollama (existe build oficial de Terminus 1), llama.cpp mediante la build GGUF del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas indios | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Terminus-1-MLX-4bit | 1,57B | no disponible (ventana deslizante 512) | en, hi, bn, ta, te, kn, ml, mr, gu, hinglish | compact-open-model-license-v1.0 | MLX, GGUF, Ollama, BF16 |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad respecto a la build BF16; el autor lo advierte explicitamente.
- Requiere trust_remote_code y revisar spark2_5.py antes de ejecutar codigo remoto, ya que la arquitectura es personalizada.
- No se documentan datos de entrenamiento, sesgos conocidos ni tasas de alucinacion.
- La longitud de contexto maxima no se especifica; las capas sliding-window limitan la atencion local a 512 tokens, aunque las capas de atencion completa pueden ampliar el alcance efectivo.
- La licencia compact-open-model-license-v1.0 es gratuita para uso comercial solo por debajo de 1M USD de ingresos anuales; por encima se requiere licencia adicional.
- El recuento de parametros de la plataforma no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- La build de 8 bits y BF16 no se han vuelto a probar con el loader actualizado.

## Enlaces

- Hugging Face: https://huggingface.co/compactintelligence-ai/Terminus-1-MLX-4bit
- Modelo base BF16: https://huggingface.co/compactintelligence-ai/Terminus-1
- Build GGUF: https://huggingface.co/compactintelligence-ai/Terminus-1-GGUF
- Demo Space: https://huggingface.co/spaces/Salvor-Hardin/Terminus-1
- Ollama: https://ollama.com/compactintelligence/terminus-1
- GitHub: https://github.com/varun29-git/terminus-1
- Integracion MLX: https://github.com/varun29-git/terminus-1/tree/main/integrations/mlx
- Colab quickstart: https://colab.research.google.com/github/varun29-git/terminus-1/blob/main/notebooks/terminus1_quickstart.ipynb
- Blog de investigacion: https://compactintelligence.in/blog/terminus-1
