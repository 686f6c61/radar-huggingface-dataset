# Aether17/Atom-100M

## Resumen

Atom-100M es un modelo de lenguaje de 100 millones de parametros desarrollado por Aether17 y publicado en Hugging Face bajo el identificador `Aether17/Atom-100M`. Se trata de un small language model (SLM) orientado a generacion de texto y conversacion, con soporte declarado para ruso e ingles, disenado para ejecutarse en entornos con recursos muy limitados mediante llama.cpp y pesos en formato GGUF. El repositorio ocupa aproximadamente 0,3 GB, lo que confirma su vocacion de despliegue ligero en CPU o GPU de gama baja.

El modelo se ha entrenado sobre una mezcla de datasets publicos que incluye `HuggingFaceFW/fineweb-edu`, `wikimedia/wikipedia`, `HuggingFaceTB/smol-smoltalk` e instruccionales en ruso como `IlyaGusev/ru_turbo_saiga` y `IlyaGusev/ru_turbo_alpaca`. La combinacion sugiere un enfoque bilingue ruso-ingles con ajuste conversacional (chat), aunque la model card no detalla proporciones ni numero de tokens de entrenamiento.

Su relevancia actual radica en el nicho de modelos ultraligeros: con 100M de parametros y licencia MIT, es candidato a prototipado rapido, experimentacion educativa y despliegue en dispositivos con menos de 1 GB de VRAM. El acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia llama, inferida por los tags `llama` y `llama.cpp`; detalles no disponibles) |
| Parametros totales | 100.390.656 (aproximadamente 100M) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | Ruso e ingles (segun tags `russian`, `english`, `ru`, `en`) |
| Licencia | MIT |
| Formato de pesos | GGUF (libreria llama.cpp); safetensors no confirmado |

## Arquitectura y entrenamiento

La informacion disponible indica que Atom-100M es un modelo de la familia llama, compatible con llama.cpp y distribuido en GGUF. No se especifican el numero de capas, dimensiones de embedding, mecanismo de atencion ni si emplea tecnicas como RoPE, GQA o atencion lineal. Tampoco se documenta el numero total de tokens de entrenamiento ni si hubo fases de RLHF, DPO o SFT sobre los datasets instruccionales.

Los datasets referenciados en los tags son `HuggingFaceFW/fineweb-edu` (corpus web filtrado por calidad educativa), `wikimedia/wikipedia` (enciclopedico multilingue), `HuggingFaceTB/smol-smoltalk` (conversacional sintetico en ingles) e `IlyaGusev/ru_turbo_saiga` y `IlyaGusev/ru_turbo_alpaca` (instruccionales en ruso). Esta mezcla apunta a un entrenamiento bilingue con ajuste conversacional, pero no se aportan proporciones, orden de mezcla ni hiperparametros. No se documentan innovaciones tecnicas destacables como decodificacion especulativa o modos de razonamiento extendido.

## Capacidades

- Generacion de texto en ruso e ingles.
- Conversacion multi-turno (tag `conversational` y pipeline `text-generation`).
- Ajuste instruccional inferido por el uso de datasets tipo alpaca y saiga.
- Compatibilidad con llama.cpp y, por extension, con el ecosistema GGUF (Ollama, servidores compatibles con endpoints).
- Capacidad de razonamiento, codigo o matematicas: no documentada; por su tamano (100M) es previsible un rendimiento muy limitado en tareas complejas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Prototipado de chatbots bilingues ruso-ingles en entornos de desarrollo: el modelo cabe en menos de 1 GB de memoria en cuantizacion GGUF, lo que permite iterar rapidamente en local antes de escalar a modelos mayores.
- Educacion y experimentacion en NLP: util para estudiar el comportamiento de un transformer de 100M entrenado con mezcla de datos web, enciclopedicos e instruccionales, sin requerir infraestructura de GPU.
- Despliegue en dispositivos de borde (edge) o Raspberry Pi: su tamano permite inferencia en CPU con llama.cpp, adecuado para demos offline o aplicaciones empotradas con generacion de texto corta.
- Generacion de texto auxiliar en pipelines de bajo coste: por ejemplo, completar plantillas, resumir frases cortas o generar respuestas en formularios, donde no se requiere alta calidad pero si baja latencia y coste.
- Filtrado o clasificacion ligera de texto en ruso: aunque no esta documentado como clasificador, el modelo puede adaptarse mediante prompting a tareas simples de etiquetado o extraccion.
- Base para fine-tuning experimental: con 100M de parametros y licencia MIT, es viable reentrenarlo o ajustarlo en un unico GPU consumer para dominios muy especificos (soporte, preguntas frecuentes, etc.).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3-0,5 GB en cuantizacion GGUF de 4 bits; en FP16 rondaria los 0,4 GB solo de pesos (200 MB de pesos mas overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobrada; tambien funciona en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con mas de 1 GB de VRAM; incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp (nativo, segun la libreria declarada), Ollama (si se publica variante GGUF compatible), servidores compatibles con la API de OpenAI (tag `endpoints_compatible`). vLLM y TGI no estan confirmados para este modelo.
- Latencia y throughput estimados: no disponibles; por el tamano, en CPU moderna se espera una generacion de decenas de tokens por segundo, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Atom-100M | 100M | no disponible | Ruso, ingles | MIT | Gated en Hugging Face |
| SmolLM2-135M | 135M | 2.048 tokens (segun documentacion publica del modelo) | Ingles principalmente | Apache 2.0 | Abierto |
| Qwen2.5-0.5B | 500M | 32.768 tokens (segun documentacion publica) | Multilingue | Apache 2.0 | Abierto |
| TinyLlama-1.1B | 1.1B | 2.048 tokens | Ingles | Apache 2.0 | Abierto |

Atom-100M es el mas pequeno del grupo y el unico con foco declarado en ruso junto a ingles. Frente a SmolLM2-135M y TinyLlama-1.1B, su ventaja es el tamano minimo y la licencia MIT; su desventaja es la ausencia de benchmarks publicados y el acceso restringido. Los datos de contexto de los modelos comparados provienen de documentacion publica general y pueden variar segun la version.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero el entrenamiento con fineweb-edu y Wikipedia puede heredar sesgos de genero, culturales y geograficos; el sesgo hacia contenido en ruso e ingles excluye otros idiomas.
- Riesgo de alucinacion: alto en un modelo de 100M, especialmente en tareas factuales, matematicas y razonamiento multi-paso.
- Limitaciones de contexto e idioma: la longitud de contexto no esta publicada; el soporte se limita a ruso e ingles segun los tags. El rendimiento en espanol u otros idiomas no esta garantizado.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face, lo que puede afectar a la automatizacion de descargas.
- Caveats para produccion: no hay benchmarks publicados, la model card no detalla arquitectura ni datos de entrenamiento, y el modelo tiene solo 4 descargas y 2 likes en el momento de la consulta, lo que indica una validacion comunitaria practicamente nula. No se recomienda su uso en produccion sin evaluacion propia.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido (etiquetas think no mencionadas).

## Enlaces

- Hugging Face: https://huggingface.co/Aether17/Atom-100M
- Datasets referenciados:
  - https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
  - https://huggingface.co/datasets/wikimedia/wikipedia
  - https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
  - https://huggingface.co/datasets/IlyaGusev/ru_turbo_saiga
  - https://huggingface.co/datasets/IlyaGusev/ru_turbo_alpaca
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
