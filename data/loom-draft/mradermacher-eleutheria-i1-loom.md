# loom-draft/mradermacher-Eleutheria-i1-loom

## Resumen

Eleutheria-i1 en formato Loom es un paquete de despliegue (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `mradermacher/Eleutheria-i1-GGUF`, en su variante cuantizada Q4_K_M. Lo publica el usuario `loom-draft` el 17 de diciembre de 2026 y está pensado para ejecutarse sobre el runtime Loom de AMD (ROCm/hrx-system), en concreto en hardware Strix Halo. No es un modelo nuevo: es una conversión de un GGUF existente a un formato de ejecución alternativo, generada automáticamente con la herramienta loom-port sin intervención de un LLM en el proceso.

El interés del paquete es de infraestructura más que de modelado: permite servir el mismo GGUF con el motor Loom en lugar de llama.cpp sobre GPUs AMD Strix Halo, con un rendimiento de decodificación declarado entre un 10 % y un 17 % superior al mejor backend de llama.cpp, a costa de un prefill considerablemente más lento (en torno al 83-85 % inferior). El autor lo etiqueta explícitamente como "draft runtime": las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo, y hace falta compilar `loom-serve` desde un commit concreto de loom-port.

La información disponible sobre el modelo subyacente (arquitectura, número de parámetros, datos de entrenamiento, idiomas o benchmarks de calidad) es muy escasa: la model card se centra en el empaquetado y en las mediciones de rendimiento del motor, no en las capacidades del modelo. Esta ficha refleja esa limitación y marca como "no disponible" todo lo que no consta en la documentación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo subyacente Eleutheria-i1; el paquete solo documenta el runtime Loom) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom); el GGUF se sirve con `-c 65536` en las comparativas con llama.cpp |
| Tipos de cuantizacion | Q4_K_M (única variante empaquetada en este repositorio) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) empaquetado como programa `.loom` + `model.json` para el runtime Loom |
| Modelo base | mradermacher/Eleutheria-i1-GGUF |
| Max output tokens | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | compatible con OpenAI (`/v1/chat/completions`) |

## Arquitectura y entrenamiento

No hay información publicada en este repositorio sobre la arquitectura del modelo Eleutheria-i1 subyacente (tipo de transformer, número de capas, atención, uso de MoE o de mecanismos lineales), ni sobre el volumen o composición de los datos de entrenamiento, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. La model card de este repositorio describe únicamente el proceso de empaquetado: los programas `.loom` se generan con loom-port (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`), sin bucle de LLM en la generación, a partir del GGUF `Eleutheria.i1-Q4_K_M.gguf` sin modificar.

La innovación técnica documentada pertenece al runtime, no al modelo: Loom ejecuta kernels generados específicamente para el GGUF sobre AMD Strix Halo, con opciones de espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`) y de pool de memoria fijo (`--pool_backing=fixed`). El paquete no incluye cabeza MTP ni drafter, por lo que la decodificación especulativa figura como no aplicable. Tampoco hay evidencia publicada de las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`): todas aparecen como "no evidence" en la model card.

## Capacidades

- Generación de texto conversacional a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición según el preset de Loom.
- Salida limitada a 4.096 tokens por respuesta en la configuración por defecto.
- Tool calling / function calling: no determinado en la documentación.
- Razonamiento o modo "thinking": no determinado; la model card no confirma ni descarta etiquetas think.
- Esfuerzo de razonamiento configurable: no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo original sí la soporta según la model card.
- Entrada y salida de audio: no aplicable.
- Decodificación especulativa: no aplicable (sin cabeza MTP ni drafter publicado para este modelo).
- Multilingüismo: no disponible.
- Concurrencia: una sola petición simultánea.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete está pensado para servir el GGUF Q4_K_M en GPUs integradas Strix Halo con el runtime Loom, aprovechando la ventaja de decodificación medida (51,7 tok/s en prompt corto y 50,8 tok/s con 32k de contexto) frente a llama.cpp ROCm.
- Asistentes conversacionales de un solo usuario: la API compatible con OpenAI y el límite de una petición concurrente encajan con estaciones de trabajo individuales donde se prioriza la latencia de decodificación sobre el throughput agregado.
- Procesamiento de documentos largos de hasta 40k tokens: el preset admite 40.960 tokens por petición, adecuado para resumir o consultar documentos extensos, aunque el prefill lento (unos 170 tok/s, entre un 83 % y un 85 % por debajo de llama.cpp) penaliza el tiempo hasta el primer token en documentos de 8k a 32k.
- Evaluación y desarrollo de kernels para ROCm: el repositorio sirve como caso de prueba reproducible de loom-port frente a llama.cpp, con mediciones y comandos de compilación documentados.
- Integración en Lemonade: una vez que hrx-loom publique la revisión necesaria, el paquete se puede instalar con `lemonade pull loom-draft/mradermacher-Eleutheria-i1-loom` y consumir desde la interfaz de Lemonade.
- Experimentación con cuantización Q4_K_M en hardware de consumo: al ser un GGUF de 4 bits, permite probar el modelo subyacente en memoria unificada de Strix Halo sin necesidad de GPUs discretas de gama alta.
- No se recomienda para cargas de servidor con múltiples usuarios concurrentes: el preset limita a una petición simultánea, y la fila de 4 streams aparece sin medir en la tabla de rendimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. Sí hay mediciones de rendimiento del runtime Loom frente a llama.cpp ROCm `llamacpp-rocm/b1412`, con el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo a 85 W:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 51,7 | +11 % |
| Decode tok/s, contexto 2k | 50,4 | +10 % |
| Decode tok/s, contexto 32k | 50,8 | +17 % |
| Prefill tok/s, documento 1k | 171,1 | -83 % |
| Prefill tok/s, documento 2k | 170,3 | -84 % |
| Prefill tok/s, documento 8k | 170,9 | -85 % |
| Prefill tok/s, documento 16k | 169,5 | -84 % |
| Prefill tok/s, documento 32k | 168,6 | -84 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | no aplicable | no aplicable |

Metodología declarada: mediana de 3 sesiones (mediana de 4 muestras para decode_2k y una muestra para el resto), Loom cronometrado por el cliente y llama.cpp por su servidor, sin barrido de ajuste en ninguno de los dos motores, con `-ngl 99 -cram 0 -c 65536 -np 1` en llama.cpp y espera activa en Loom. El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Los runners varían entre sesiones, y un margen dentro de ±3 % se considera empate. Medición realizada el 20 de diciembre de 2026 en un runner X2-LA03-S04-D03 con Linux, hrx-loom desde loom-port `85a695125d` y hrx-system `cffb8e5`. La roofline no se calculó.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Al tratarse de un GGUF Q4_K_M, el peso en memoria es aproximadamente de 4 bits por parámetro más las estructuras de contexto, pero el número de parámetros del modelo no consta.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada), único hardware con mediciones publicadas; los benchmarks se hicieron en runners AMD DevLab Dispatch a 85 W.
- GPU de consumo: el paquete está orientado específicamente a Strix Halo mediante el runtime Loom (ROCm). No hay datos de ejecución en GPUs NVIDIA ni en otras AMD.
- Opciones de despliegue: `loom-serve` (compilado desde loom-port `85a695125d` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), o Lemonade cuando hrx-loom publique la revisión compatible. El GGUF original también puede servirse con llama.cpp ROCm, que es precisamente la referencia de la comparativa.
- Latencia y throughput: decodificación de 50,4 a 51,7 tok/s según longitud de contexto; prefill de 168,6 a 171,1 tok/s en documentos de 1k a 32k; una única petición concurrente.
- Configuración recomendada en la model card: `--device=amdgpu://?completion_spin_ns=4294967295` con `--pool_backing=fixed` para reproducir las cifras publicadas.

## Comparativa con modelos similares

No hay información suficiente para comparar Eleutheria-i1 con otros modelos de su categoría en parámetros, contexto o calidad, ya que no constan ni el tamaño ni los benchmarks del modelo subyacente. La única comparativa documentada es de motor de ejecución, no de modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1412 |
|---|---|---|
| Modelo servido | Eleutheria.i1 Q4_K_M | Eleutheria.i1 Q4_K_M |
| Decode, prompt corto | 51,7 tok/s | referencia (Loom +11 %) |
| Decode, 32k contexto | 50,8 tok/s | referencia (Loom +17 %) |
| Prefill, 32k | 168,6 tok/s | referencia (Loom -84 %) |
| Decodificación especulativa | no aplicable | no aplicable |
| Estado | draft runtime, requiere compilación manual | versión publicada estable |
| Contexto configurado | 40.960 tokens por petición | 65.536 tokens (`-c 65536`) |

## Limitaciones y advertencias

- Estado de borrador: el paquete no funciona con hrx-loom 0.3.0 ni con Lemonade publicados; exige compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Sin evidencia de corrección: las cuatro puertas de verificación (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence", por lo que no hay garantía publicada de que la salida coincida con la referencia de llama.cpp.
- Prefill muy lento: entre un 83 % y un 85 % por debajo de llama.cpp, lo que penaliza cargas con documentos largos o prompts extensos.
- Concurrencia limitada a una petición simultánea en el preset; la fila de 4 streams no se midió.
- Sin decodificación especulativa: el GGUF no incluye cabeza MTP y no hay drafter publicado para este modelo.
- Entrada de imagen no soportada por Loom aunque el modelo original sí la soporta.
- Tool calling, razonamiento y muestreo no determinados: no hay documentación que confirme su funcionamiento en este runtime.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar la licencia y los términos del modelo base `mradermacher/Eleutheria-i1-GGUF` y del modelo original de Eleutheria.
- Riesgo de alucinación y sesgos: no disponible; no hay evaluación publicada del modelo subyacente.
- Idiomas soportados: no disponible, lo que impide garantizar un rendimiento correcto fuera del idioma principal del modelo.
- Hardware restringido: las mediciones y el soporte del runtime se limitan a AMD Strix Halo con ROCm; no hay datos para otras GPUs.
- Repositorio con muy poca tracción (41 descargas, 0 likes) y sin pipeline declarado, lo que reduce la probabilidad de soporte comunitario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-Eleutheria-i1-loom
- Modelo base GGUF: https://huggingface.co/mradermacher/Eleutheria-i1-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade Server: https://lemonade-server.ai/docs/guide/install/
- Ejecución de medición (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50595968564
