# GENTEL-Lab/EVA-1.4B-GLM

## Resumen

EVA-1.4B-GLM es un modelo fundacional generativo para diseno de secuencias de ARN (RNA) desarrollado por GENTEL-Lab. Se trata de un transformer decoder-only con arquitectura de mezcla de expertos (MoE, 8 expertos, top-2) de 1.4B parametros, entrenado con objetivos combinados de modelado de lenguaje causal (CLM) y modelado de lenguaje generalizado (GLM), lo que le permite tanto la generacion condicional de secuencias como el relleno enmascarado (masked infilling).

El modelo se entrena sobre OpenRNA-v1-114M, un corpus de 114 millones de secuencias de ARN de longitud completa, y esta disenado para tareas de diseno de secuencias biologicas. Su relevancia radica en aplicar tecnicas de modelado de lenguaje a gran escala a un dominio cientifico especializado, con una ventana de contexto de 8.192 tokens que permite manejar secuencias de ARN largas.

El trabajo fue publicado en *Nature Machine Intelligence* (2026) y se distribuye bajo licencia Apache-2.0 con pesos en formato safetensors. Aunque la etiqueta de pipeline es text-generation y el idioma declarado es ingles, el modelo opera sobre el alfabeto de nucleotidos del ARN, no sobre lenguaje natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Mixture-of-Experts (8 expertos, top-2) |
| Parametros totales | 1.418.699.776 (1.4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (declarado); dominio real: secuencias de ARN |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

EVA-1.4B-GLM emplea una arquitectura transformer decoder-only con capas de mezcla de expertos (MoE) que combina 8 expertos con enrutamiento top-2, lo que activa un subconjunto de parametros por token. El modelo se entrena con dos objetivos simultaneos: modelado de lenguaje causal (CLM), orientado a la generacion autorregresiva de secuencias, y modelado de lenguaje generalizado (GLM), que habilita el relleno de regiones enmascaradas dentro de una secuencia. Esta combinacion permite cubrir tanto la generacion condicional como la edicion e infilling de ARN.

El corpus de entrenamiento es OpenRNA-v1-114M, compuesto por 114 millones de secuencias de ARN de longitud completa. La model card no detalla el numero total de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los pesos publicados en safetensors se convirtieron sin perdida desde el archivo fijado `EVA_1.4B_GLM`, segun indica el autor.

## Capacidades

- Generacion condicional de secuencias de ARN.
- Relleno enmascarado (masked infilling) de regiones dentro de una secuencia de ARN.
- Modelado generativo de secuencias biologicas de hasta 8.192 tokens de contexto.
- Diseno de secuencias mediante objetivos combinados CLM y GLM.
- Soporte de inferencia por CLI (`eva-predict`, `eva-generate`, `eva-evolve`) segun el repositorio GitHub.
- Integracion con flujos de diseno evolutivo (`eva-evolve`).
- Capacidades de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues de lenguaje natural: no disponible; el dominio es secuencial biologico.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Diseno de secuencias de ARN con propiedades deseadas: el modelo genera secuencias condicionadas a un contexto, aprovechando el objetivo CLM para producir candidatos que luego se filtran experimentalmente.
- Relleno de regiones en secuencias de ARN: gracias al objetivo GLM, permite enmascarar un tramo y generar alternativas coherentes con el resto de la secuencia, util en optimizacion de motivos o regiones regulatorias.
- Optimizacion evolutiva de secuencias: la CLI `eva-evolve` sugiere un flujo iterativo de generacion y seleccion para refinar candidatos de ARN en pipelines de diseno.
- Investigacion en biologia computacional: sirve como modelo fundacional para extraer representaciones o generar datos sinteticos de ARN en estudios de estructura-funcion.
- Prototipado rapido en cloud sin codigo: mediante el servidor web de Tamarind Bio se puede ejecutar EVA sin infraestructura propia para validar hipotesis iniciales.
- Reproduccion de resultados cientificos: el archivo fijado `EVA_1.4B_GLM` y el cuaderno de Colab permiten reproducir los experimentos del paper en entornos controlados.
- Generacion de candidatos para cribado experimental: el contexto de 8.192 tokens permite manejar secuencias largas de ARN en una sola pasada, reduciendo la fragmentacion en el diseno de constructos extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 5,7 GB solo para pesos, mas memoria de activaciones y cache KV.
- VRAM estimada en fp16/bf16: aproximadamente 2,8 GB para pesos, con overhead adicional segun longitud de contexto.
- GPU recomendadas: no especificadas por el autor; por tamano, una GPU con 8-16 GB de VRAM (por ejemplo, RTX 4090, A100) deberia ser suficiente para inferencia en fp16.
- Cabe en GPU de consumo: previsiblemente si, en modelos con al menos 8 GB de VRAM en fp16, aunque el autor no lo confirma.
- Opciones de despliegue: el autor proporciona `ModelLoader` del repositorio GitHub, CLI (`eva-predict`, `eva-generate`, `eva-evolve`), Docker y un cuaderno de Colab. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables en la informacion proporcionada; no disponible.

## Limitaciones y advertencias

- El modelo opera sobre secuencias de ARN, no sobre lenguaje natural; la etiqueta `text-generation` y el idioma `en` pueden inducir a error sobre su uso real.
- No se detallan sesgos conocidos ni evaluaciones de robustez en la informacion disponible.
- Riesgo de alucinacion: como modelo generativo de secuencias, puede producir secuencias de ARN no validas biologicamente; se requiere validacion experimental.
- Limitaciones de contexto: ventana de 8.192 tokens; secuencias mas largas requieren truncado o fragmentacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre la idoneidad clinica o bioseguridad de las secuencias generadas.
- Caveat para produccion: el modelo tiene 0 descargas y 0 likes en el momento de la ficha, y no se han publicado datos de cuantizacion ni de despliegue en servidores de inferencia estandar.
- No se especifican los parametros activos del MoE ni el numero de tokens de entrenamiento, lo que dificulta estimar coste computacional y calidad.

## Enlaces

- Hugging Face: https://huggingface.co/GENTEL-Lab/EVA-1.4B-GLM
- Paper (Nature Machine Intelligence, DOI 10.1038/s42256-026-01321-w): https://www.nature.com/articles/s42256-026-01321-w
- Servidor web sin codigo (Tamarind Bio): https://app.tamarind.bio/tools/eva
- Sitio web: https://evabio.net/
- GitHub: https://github.com/GENTEL-lab/EVA
- Cuaderno Colab de inicio rapido: https://colab.research.google.com/github/GENTEL-lab/EVA/blob/main/examples/notebooks/EVA_QuickStart_Colab.ipynb
- Archivo fijado de reproduccion del paper: https://huggingface.co/GENTEL-Lab/EVA
- Dataset OpenRNA-v1-114M: https://huggingface.co/datasets/GENTEL-Lab/OpenRNA-v1-114M
