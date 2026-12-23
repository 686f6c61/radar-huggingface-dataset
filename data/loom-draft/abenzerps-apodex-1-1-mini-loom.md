# loom-draft/abenzerps-Apodex-1.1-mini-loom

## Resumen

Apodex-1.1-mini-loom es un paquete de inferencia en formato Loom (`.loom` más un `model.json`) publicado por el usuario loom-draft a partir del checkpoint GGUF sin modificar `abenzerps/Apodex-1.1-mini-GGUF`, en concreto la cuantización `Apodex-1.1-mini-Q4_K_M.gguf`. No es un modelo entrenado desde cero ni un fine-tune nuevo: es un artefacto de portabilidad generado con la herramienta `loom-port`, que traduce los programas y metadatos del GGUF a un formato ejecutable por el runtime `loom-serve` del ecosistema HRX/ROCm.

El interés del paquete es de infraestructura más que de modelado: permite servir el modelo sobre GPUs AMD (en concreto Strix Halo) con un runtime propio que, según las mediciones del autor, iguala o supera ligeramente a llama.cpp ROCm en decodificación y prefill en varios rangos de contexto. El repositorio ocupa 0,1 GB y se publica bajo licencia MIT.

Se trata de un artefacto en estado de borrador: los programas se generaron con un commit concreto de `loom-port` y requieren compilar `loom-serve` desde ese mismo commit, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del GGUF base `abenzerps/Apodex-1.1-mini-GGUF`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite del preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (única incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Q4_K_M) empaquetado como programas `.loom` + `model.json` |
| Concurrencia | 1 petición concurrente |
| Tokens máximos de salida | 4.096 (preset `max_tokens`) |
| API | estilo OpenAI `/v1/chat/completions` |
| Entrada de imagen | no soportada por Loom (el modelo base sí la tiene) |
| Decodificación especulativa | no aplicable (sin cabeza MTP en el GGUF ni drafter publicado) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo base: el paquete no incluye detalles sobre tipo de transformer, número de capas, dimensión oculta ni proceso de entrenamiento, y la model card se limita a referenciar el checkpoint `abenzerps/Apodex-1.1-mini-GGUF`. Tampoco se documentan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

Lo que sí está documentado es la capa de portabilidad: `loom-port` (commit `85a695125d`) genera los programas `.loom` a partir del GGUF sin modificar los pesos y sin intervención de un LLM en el bucle. Los programas se construyen contra ROCm/hrx-system `cffb8e5e85` con backports de runtime propios de `loom-port`. La ejecución se realiza con `loom-serve`, con dos ajustes relevantes: `completion_spin_ns=4294967295`, que activa espera activa para las finalizaciones de GPU, y `--pool_backing=fixed`, que reserva el pool de memoria del preset por adelantado en lugar de crecer de forma elástica.

## Capacidades

- Generación de texto y chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, con ventana suficiente para documentos largos.
- Salida limitada a 4.096 tokens por respuesta según el preset.
- Tool calling: no determinado en la model card.
- Razonamiento y modo de pensamiento: no determinado; el paquete no declara etiquetas think.
- Decodificación especulativa: no aplicable en este GGUF.
- Entrada de imagen: no soportada por el runtime Loom, aunque el modelo base sí la admite.
- Entrada y salida de audio: no aplicable.
- Multilingüismo: no disponible.
- Concurrencia: una sola petición simultánea en la configuración del preset.

## Casos de uso

- Servir el modelo en GPUs AMD Strix Halo con un runtime alternativo a llama.cpp: el paquete incluye los programas ya portados y un preset ajustado, de modo que basta con `loom-fetch` y `loom-serve` para levantar un endpoint de chat sin compilar el GGUF.
- Evaluación comparativa de runtimes en hardware AMD: el paquete incorpora `info.json` con las mediciones brutas y la metodología, lo que facilita reproducir la comparación frente a llama.cpp ROCm en condiciones idénticas.
- Procesado de documentos largos en local: con 40.960 tokens de contexto y un prefill medido de 1.215,5 tok/s a 32k, es viable resumir o extraer información de documentos extensos en una máquina con GPU integrada.
- Integración en prototipos con API OpenAI-compatible: el endpoint `/v1/chat/completions` permite apuntar clientes existentes al servidor local cambiando solo la URL base, útil para pruebas de concepto de asistentes conversacionales.
- Experimentación con el formato Loom: el repositorio sirve como ejemplo real de empaquetado de un GGUF en programas `.loom` y de cómo se construye el runtime desde un commit concreto.
- Despliegue en entornos con requisitos de licencia permisiva: al ser MIT y no requerir servicios en la nube, encaja en infraestructura local con restricciones de soberanía de datos.

## Benchmarks y rendimiento

Mediciones del autor en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D06) a 85 W, comparando Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412` con el mismo GGUF y los mismos prompts. Valores en tokens por segundo; margen frente al mejor llama.cpp (ROCm o Vulkan):

| Métrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 77,7 | +9 % |
| Decode tok/s, contexto 2k | 75,3 | +7 % |
| Decode tok/s, contexto 32k | 55,4 | -4 % |
| Prefill tok/s, documento 1k | 1.477,5 | +12 % |
| Prefill tok/s, documento 2k | 1.696,5 | +22 % |
| Prefill tok/s, documento 8k | 1.705,1 | +19 % |
| Prefill tok/s, documento 16k | 1.480,0 | +13 % |
| Prefill tok/s, documento 32k | 1.215,5 | +6 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | no aplicable | no aplicable |

Metodología declarada: mediana de 3 sesiones (cada sesión, mediana de sus muestras; 2 muestras para `decode_2k` y una para el resto), sin barrido de ajustes en ninguno de los dos motores, llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de ±3 % se considera empate. El techo roofline no se calculó. Medición realizada el 2026-12-19.

No hay resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del checkpoint Q4_K_M no se indica, aunque el repositorio completo ocupa 0,1 GB.
- GPU objetivo declarada: AMD Strix Halo (iGPU), con el backend `amdgpu://` de `loom-serve`.
- No se documenta compatibilidad con NVIDIA ni con GPUs de escritorio AMD discretas.
- Despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port`) o Lemonade mediante `lemonade pull loom-draft/abenzerps-Apodex-1.1-mini-loom`, con la salvedad de que la versión publicada de hrx-loom 0.3.0 no sirve estos programas.
- Rendimiento medido: 77,7 tok/s de decodificación en prompt corto y hasta 1.705,1 tok/s de prefill en documentos de 8k sobre Strix Halo a 85 W.
- El ajuste `completion_spin_ns=4294967295` consume CPU mientras hay trabajo en GPU; conviene tenerlo en cuenta en máquinas con pocos núcleos.

## Comparativa con modelos similares

| Aspecto | Apodex-1.1-mini-loom | Apodex-1.1-mini-GGUF (base) | llama.cpp ROCm con el mismo GGUF |
|---|---|---|---|
| Formato | Programas `.loom` + `model.json` | GGUF Q4_K_M | GGUF Q4_K_M |
| Runtime | `loom-serve` (HRX) | llama.cpp, Ollama, etc. | llama.cpp ROCm b1412 |
| Contexto | 40.960 tokens | no disponible | 65.536 configurado en el benchmark |
| Licencia | MIT | no disponible | según el GGUF base |
| Decode corto (Strix Halo) | 77,7 tok/s | no disponible | ~71 tok/s (inferido del margen +9 %) |
| Prefill 8k (Strix Halo) | 1.705,1 tok/s | no disponible | ~1.433 tok/s (inferido del margen +19 %) |
| Madurez | Borrador, requiere compilar el runtime | Estable | Estable |

No se dispone de comparación con otros modelos de la misma categoría (mismo tamaño o misma tarea) porque no se publican parámetros ni benchmarks de calidad del modelo base.

## Limitaciones y advertencias

- Estado de borrador: los programas se generaron con un commit concreto de `loom-port` y no funcionan con hrx-loom 0.3.0 ni con Lemonade en su versión publicada; hay que compilar `loom-serve` desde ese commit.
- Ausencia total de controles de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "sin evidencia" en la model card, por lo que no hay garantía documentada de que la salida coincida con la de llama.cpp o con la matemática exacta del modelo.
- Concurrencia limitada a una petición simultánea, lo que descarta escenarios de servidor con carga paralela.
- Sin soporte de entrada de imagen en Loom, pese a que el modelo base sí la admite.
- Tool calling, razonamiento y parámetros de muestreo sin determinar.
- Idiomas soportados no disponibles; no se puede asumir buen rendimiento en castellano.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- El margen frente a llama.cpp es negativo (-4 %) en decodificación con contexto de 32k y está dentro del ruido de medición (±3 %) en varios rangos; las cifras provienen de un único tipo de runner y pueden no trasladarse a otro hardware.
- La licencia MIT del paquete no necesariamente cubre los pesos del modelo base; conviene verificar la licencia de `abenzerps/Apodex-1.1-mini-GGUF` antes de uso comercial.
- Los resultados de la búsqueda web devuelven páginas de Loom (la herramienta de grabación de vídeo) y de la marca textil Loom, sin relación con este artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/abenzerps-Apodex-1.1-mini-loom
- Modelo base GGUF: https://huggingface.co/abenzerps/Apodex-1.1-mini-GGUF
- Herramienta de portado: https://github.com/loom-fun/loom-port
- Commit usado para generar los programas: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime HRX/ROCm: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50518392724
