# master-is-six/Web-Qwen3.5-9B-Uncensored-GGUF

## Resumen
Web-Qwen3.5-9B-Uncensored-GGUF es la distribucion en formato GGUF del modelo Web-Qwen3.5-9B-Uncensored, un ajuste fino del Qwen/Qwen3.5-9B orientado a desarrollo web frontend y con las capas de rechazo atenuadas mediante una tecnica de "abliteration" de baja distorsion. Lo publica el usuario master-is-six bajo licencia Apache-2.0 y combina una fase de SFT verificable sobre HTML, CSS, JS y SVG con una fase de alineacion posterior, de modo que no se trata de una simple ablacion sin entrenamiento.

El modelo base tiene 8.953.803.264 parametros (unos 9B) y es multimodal de tipo image-text-to-text, con un proyector de vision nativo en F16 que se distribuye aparte. La familia se presenta como una suite de cuantizaciones calibradas con imatrix en seis niveles, con una cuantizacion propietaria "Optimal-Quant-DP" (DP-5GB, 4,82 GiB) que el autor situa por debajo de IQ4_XS en tamano y por encima de Q4_K_M en perplejidad.

Su relevancia practica esta en que permite ejecutar un modelo de 9B con vision y contexto de 32K en GPUs de consumo de 6 a 12 GB de VRAM mediante llama.cpp, Ollama o LM Studio, algo util para generar interfaces web y para tareas de captura de pantalla a codigo, aunque con las cautelas propias de un modelo "uncensored" y de un autor independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-9B; no se detalla la variante interna |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server con `-c 32768`) |
| Tipos de cuantizacion | DP-5GB (Optimal-Quant-DP, 4,82 GiB), IQ4_XS (4,9 GiB), Q4_K_M (5,3 GiB), Q5_K_M (6,1 GiB), Q6_K (6,9 GiB), Q8_0 (8,9 GiB); proyector de vision mmproj-F16 (876 MiB) |
| Idiomas soportados | en, zh, ja |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); fuente BF16 en el repo del modelo base |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con capacidad de vision, y se distribuye cuantizado en GGUF con calibracion imatrix. El autor describe dos fases de post-entrenamiento: primero un SFT especializado en frontend con datos verificables de HTML, CSS, JS y SVG, y despues una fase de alineacion. Sobre esa base se aplica un algoritmo de abliteration de baja distorsion que, segun la model card, supera a los metodos convencionales con una perdida de capacidades minima. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO mas alla de la mencion generica a SFT y RL en las etiquetas.

La innovacion tecnica mas destacable es la cuantizacion "Optimal-Quant-DP", presentada como un punto estrictamente Pareto: el archivo DP-5GB ocupa 4,82 GiB y, segun el autor, supera en perplejidad a Q4_K_M con un tamano inferior a IQ4_XS. El soporte multimodal se resuelve con un proyector de vision separado (`mmproj-F16.gguf`) que debe cargarse con `--mmproj` en llama.cpp o colocarse junto al GGUF en LM Studio.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles, chino y japones.
- Generacion de codigo frontend: HTML, CSS, JavaScript y SVG, con SFT especifico de dominio.
- Razonamiento y matematicas basicas heredados del modelo base Qwen3.5-9B.
- Vision: entrada de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj-F16, orientada a tareas de captura de pantalla a codigo.
- Modo thinking del modelo base, desactivable con `enable_thinking=False` en la plantilla de chat.
- Compatibilidad con endpoints y con los ecosistemas llama.cpp, Ollama y LM Studio.
- Comportamiento "uncensored" o abliterated: menor tendencia a rechazar peticiones.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso
- Generacion de interfaces web: el modelo produce HTML, CSS y JS a partir de una descripcion, apoyado en el SFT verificable de frontend, y puede iterarse en conversacion multi-turno con 32K de contexto.
- Captura de pantalla a codigo: con el proyector de vision se le puede pasar una imagen de una UI y pedirle el marcado y los estilos correspondientes, util para prototipado rapido.
- Maquetacion de componentes SVG: genera graficos vectoriales y logotipos sencillos directamente como codigo, sin herramientas externas.
- Asistente de desarrollo en local: integrado en Ollama o LM Studio sobre una GPU de consumo de 8-12 GB para autocompletar y refactorizar fragmentos de frontend sin enviar codigo a la nube.
- Prototipado de baja latencia en portatiles: la cuantizacion DP-5GB (4,82 GiB) permite ejecutarlo en GPUs de 6 GB de VRAM, adecuado para demos y entornos de desarrollo con recursos limitados.
- Traduccion y atencion al cliente en ingles, chino y japones: conversaciones multi-turno con contexto largo para soporte tecnico en esos tres idiomas.
- Experimentacion en investigacion sobre alineacion y abliteration: sirve como caso de estudio de un ajuste "uncensored" con evaluacion pareada frente al modelo base.

## Benchmarks y rendimiento
La model card anuncia una seccion de benchmarks oficiales sobre el 100% del conjunto de test (IFEval, GSM8K, ARC-Challenge, HumanEval+), con comparacion pareada frente a Qwen/Qwen3.5-9B, pero la tabla de resultados aparece vacia en la informacion proporcionada. No se han publicado cifras numericas de benchmarks en la informacion disponible, mas alla de la mencion a una media global del 75,87% y un 94,42% en ScreenSpot-v2 para el modelo hermano Jumping-Omni-Qwen3.5-9B-Uncensored, que no corresponde a este modelo.

## Requisitos de hardware
- VRAM estimada: unos 6 GB con DP-5GB (4,82 GiB), unos 8 GB con Q4_K_M (5,3 GiB), 8-12 GB con Q5_K_M (6,1 GiB) y 12 GB o mas con Q8_0 (8,9 GiB); el proyector de vision anade 876 MiB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 para cuantizaciones altas; A100 o H100 para la version BF16 del modelo base.
- Cabe en GPU de consumo: si, desde 6-8 GB de VRAM con las cuantizaciones bajas.
- Despliegue: llama.cpp (`llama-server` con `-ngl 99 -c 32768 -fa on`), Ollama (`ollama run hf.co/master-is-six/Web-Qwen3.5-9B-Uncensored-GGUF:Q4_K_M`), LM Studio; vLLM solo para la version BF16.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Web-Qwen3.5-9B-Uncensored-GGUF | ~9B | 32.768 | Si (mmproj F16) | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Si | Apache-2.0 | BF16 en HF |
| Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF (mismo autor) | ~9B | no disponible | Si | Apache-2.0 | GGUF en HF |

No se dispone de datos de rendimiento comparado en la informacion proporcionada para establecer diferencias cuantitativas con alternativas de otros autores.

## Limitaciones y advertencias
- Modelo "uncensored" o abliterated: la atenuacion de rechazos puede producir contenido inapropiado o inseguro; requiere filtros propios en produccion.
- Riesgo de alucinacion inherente a un modelo de 9B, especialmente en razonamiento complejo y en generacion de codigo no verificado.
- Idiomas documentados limitados a ingles, chino y japones; el rendimiento en castellano no esta evaluado.
- La tabla de benchmarks oficiales aparece sin cifras en la informacion disponible, por lo que las afirmaciones de rendimiento del autor no se pueden contrastar.
- Es una cuantizacion GGUF: no debe cargarse el archivo `*.imatrix.gguf` como modelo, y las tareas de vision fallan si no se adjunta el mmproj.
- Proyecto de un autor independiente con 0 likes y creado en diciembre de 2026; menor madurez y soporte que las distribuciones oficiales.
- Licencia Apache-2.0 permite uso comercial, pero la condicion de modelo derivado de Qwen3.5 conviene verificarla con la licencia del modelo base.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored-GGUF
- Modelo base del ajuste (BF16): https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Artefactos de evaluacion: https://huggingface.co/master-is-six/Web-Qwen3.5-9B-Uncensored/tree/main/eval_artifacts/full_benchmarks
- Modelo hermano de la suite: https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
