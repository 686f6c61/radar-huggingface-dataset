# mradermacher/Qim-5B-i1-GGUF

## Resumen

Qim-5B-i1-GGUF es la distribucion en formato GGUF del modelo Qim-5B, un ajuste fino (SFT) del Qwen3-4B-Instruct-2507 orientado a generacion de codigo, en particular a programacion en C++ con la libreria Dear ImGui. El modelo base fue desarrollado por Antinimus y esta cuantizado por mradermacher, un autor habitual en el ecosistema GGUF. Con 4.829.914.624 parametros totales, se posiciona en la categoria de modelos pequenos (aproximadamente 5B) que pueden ejecutarse en hardware de consumo.

La relevancia de esta ficha radica en que combina tres elementos: una base solida (Qwen3-4B-Instruct-2507, con licencia Apache 2.0), un ajuste fino especializado en un dominio tecnico concreto (codigo C++ e interfaces con Dear ImGui) y un conjunto amplio de cuantizaciones imatrix que van desde 1,3 GB hasta 4,1 GB. Esto permite desplegar el modelo en escenarios muy diversos, desde entornos con recursos muy limitados hasta configuraciones que priorizan la calidad.

El modelo conserva las capacidades de razonamiento y modo thinking de la familia Qwen3, e incluye soporte para ingles y ruso segun la model card. Su licencia Apache 2.0 facilita el uso comercial sin restricciones adicionales, lo que lo convierte en una opcion atractiva para herramientas de desarrollo asistido por IA en entornos de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.829.914.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (imatrix) |
| Idiomas soportados | ingles, ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones imatrix); el modelo base en safetensors |
| Tamano del repo | 57,0 GB (incluye todas las cuantizaciones) |
| Cuantizacion mas pequena | i1-IQ1_S (1,3 GB) |
| Cuantizacion mas grande | i1-Q6_K (4,1 GB) |

## Arquitectura y entrenamiento

El modelo base Antinimus/Qim-5B es un ajuste fino supervisado (SFT) de Qwen3-4B-Instruct-2507, un transformer decoder-only de la familia Qwen3. La model card del repositorio cuantizado no detalla la composicion exacta del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO adicionales. Los tags del modelo indican que se trata de un fine-tune con SFT orientado a codigo, C++, Dear ImGui, razonamiento y modo thinking.

La innovacion principal de esta distribucion es el uso de cuantizaciones imatrix (importancia matrix), generadas con el algoritmo de mradermacher a partir del modelo original. Las cuantizaciones imatrix ponderan la importancia de cada tensor durante la cuantizacion, lo que en general produce una mejor relacion calidad/tamano que las cuantizaciones estaticas equivalentes. El repositorio incluye tambien el fichero imatrix (0,1 GB) para que otros usuarios puedan generar sus propias cuantizaciones. Existe una version con cuantizaciones estaticas en mradermacher/Qim-5B-GGUF.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, heredado de Qwen3.
- Generacion de codigo, con especial enfasis en C++ y en interfaces construidas con Dear ImGui.
- Capacidades conversacionales multi-turno.
- Soporte de tool calling / function calling (heredado de la base Qwen3-Instruct).
- Capacidades multilingues limitadas a ingles y ruso segun la model card.
- Modo de razonamiento explicito mediante etiquetas think.
- Compatible con endpoints de inferencia (tag endpoints_compatible).

## Casos de uso

- Asistencia en desarrollo de interfaces C++ con Dear ImGui: el modelo puede generar y completar codigo de UI (ventanas, widgets, layouts) adaptado a la API de Dear ImGui, lo que acelera el prototipado de herramientas internas y editores.
- Autocompletado de codigo en IDE: integrado en un servidor local compatible con llama.cpp u Ollama, puede ofrecer sugerencias de codigo C++ con baja latencia gracias a su tamano reducido.
- Generacion de codigo en pipelines de CI/CD: mediante tool calling, puede integrarse en flujos automatizados para generar pruebas, parches o documentacion tecnica.
- Despliegue en entornos con recursos limitados: las cuantizaciones de 1,3-2,1 GB permiten ejecutar el modelo en portatiles y equipos sin GPU dedicada, manteniendo capacidades de codigo aceptables.
- Traduccion tecnica ingles-ruso: el soporte bilingue permite traducir documentacion tecnica o comentarios de codigo entre ambos idiomas.
- Prototipado rapido de herramientas de escritorio: combinado con Dear ImGui, el modelo puede generar esqueletos de aplicaciones de escritorio completos a partir de una descripcion en lenguaje natural.
- Educacion y formacion en C++: puede explicar fragmentos de codigo, sugerir refactorizaciones y responder dudas sobre la API de Dear ImGui en un entorno local sin dependencia de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (aproximada, incluye overhead de contexto):
  - i1-IQ1_S (1,3 GB): ~2 GB de VRAM.
  - i1-IQ2_M (1,9 GB): ~2,5 GB de VRAM.
  - i1-Q3_K_M (2,6 GB): ~3,5 GB de VRAM.
  - i1-Q4_K_M (3,1 GB): ~4 GB de VRAM.
  - i1-Q5_K_M (3,6 GB): ~4,5 GB de VRAM.
  - i1-Q6_K (4,1 GB): ~5 GB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100. Cabe holgadamente en cualquier GPU consumer con 6 GB o mas.
- Cabe en GPU consumer: si, desde GTX 1660 6 GB / RTX 3050 8 GB en adelante con cuantizaciones Q4 o superiores. Las cuantizaciones IQ1-IQ2 pueden ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui, y servidores compatibles con la API de OpenAI. Tambien puede usarse con transformers cargando el modelo base en safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano (5B) y las cuantizaciones Q4, se espera un throughput alto en GPU consumer, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qim-5B-i1-GGUF | 4,83B | no disponible | Apache 2.0 | GGUF (imatrix) | Fine-tune de Qwen3-4B para C++/Dear ImGui |
| Qwen3-4B-Instruct-2507 | ~4B | no disponible | Apache 2.0 | safetensors, GGUF | Modelo base, capacidades generales |
| Qwen2.5-Coder-7B | ~7B | 32K (tipico) | Apache 2.0 | safetensors, GGUF | Especializado en codigo, mayor tamano |
| DeepSeek-Coder-6.7B | ~6,7B | 16K (tipico) | DeepSeek License | safetensors, GGUF | Especializado en codigo |

La comparativa se basa en caracteristicas generales de modelos de la misma categoria; no se dispone de resultados de benchmarks comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- El ajuste fino esta muy especializado en C++ y Dear ImGui; su rendimiento en otros lenguajes o dominios puede degradarse respecto al modelo base.
- Solo soporta ingles y ruso segun la model card; el rendimiento en castellano no esta garantizado.
- Las cuantizaciones de baja calidad (IQ1, IQ2, Q2_K_S) pueden introducir degradacion notable en la coherencia y en la generacion de codigo correcto; se recomienda Q4_K_M o superior para uso en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en APIs especificas como Dear ImGui, donde puede inventar funciones o parametros inexistentes.
- No se dispone de informacion sobre sesgos conocidos ni sobre la composicion del dataset de entrenamiento, lo que dificulta evaluar su robustez.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base (Qwen3-4B-Instruct-2507, tambien Apache 2.0) y de los datos de entrenamiento del fine-tune.
- El tamano del repo (57 GB) incluye todas las cuantizaciones; conviene descargar solo el fichero GGUF necesario.
- No se han publicado benchmarks, por lo que las afirmaciones de calidad deben validarse con evaluaciones propias.

## Enlaces

- Repositorio Hugging Face (GGUF imatrix): https://huggingface.co/mradermacher/Qim-5B-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Qim-5B-GGUF
- Modelo base: https://huggingface.co/Antinimus/Qim-5B
- Modelo Qwen3-4B-Instruct-2507 (base original): https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Pagina de descargas del autor: https://hf.tst.eu/model#Qim-5B-i1-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
