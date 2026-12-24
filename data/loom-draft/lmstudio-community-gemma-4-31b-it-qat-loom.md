# loom-draft/lmstudio-community-gemma-4-31B-it-QAT-loom

## Resumen

`loom-draft/lmstudio-community-gemma-4-31B-it-QAT-loom` es un paquete de ejecución en formato Loom (`.loom` y `model.json`) para el checkpoint GGUF `gemma-4-31B-it-QAT-Q4_0.gguf` de lmstudio-community, derivado a su vez del modelo Gemma 4 31B instruct con cuantización asistida por entrenamiento (QAT) de Google. Lo publica el usuario `loom-draft` y se genera automáticamente con la herramienta `loom-port` (sin intervención de un LLM en el proceso) frente a ROCm/hrx-system.

No es un modelo nuevo ni un fine-tune: es un artefacto de despliegue que traduce el GGUF Q4_0 original a programas ejecutables por el runtime Loom sobre GPU AMD (en concreto, Strix Halo). Su relevancia radica en que permite servir un modelo de 31B en cuantización 4 bits con API compatible con OpenAI y una ventana declarada de 40.960 tokens por petición, compitiendo directamente con llama.cpp sobre la misma GPU.

Se trata de un borrador de runtime: los programas se compilaron contra un commit concreto de `loom-port` (`85a695125d`) y las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlos, por lo que su uso en producción exige compilar `loom-serve` desde ese mismo commit. El repositorio, creado el 23 de diciembre de 2026, registra 254 descargas y 0 likes, y no incluye información sobre parámetros, arquitectura ni entrenamiento del modelo subyacente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Gemma 4 31B; no se detalla en la información proporcionada) |
| Parámetros totales | no disponible (el nombre del checkpoint indica 31B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por petición (preset de Loom) |
| Tipos de cuantización | GGUF Q4_0 (QAT); el paquete se sirve sin recuantizar |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como programas `.loom` + `model.json`) |

Otros parámetros operativos declarados en la model card:

| Parámetro | Valor |
|---|---|
| Tokens máximos de salida | 4.096 (límite del preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | compatible con OpenAI: `/v1/chat/completions` en `127.0.0.1:8080` |
| Backend | AMD ROCm / hrx-loom 0.3.0 (borrador, requiere build propio de `loom-serve`) |
| Decodificación especulativa | no aplicable (sin cabeza MTP en el GGUF ni drafter publicado para este modelo) |
| Entrada de imagen | no soportada por Loom (el modelo upstream sí la tiene) |
| Entrada/salida de audio | no soportada por Loom (el modelo upstream sí la tiene) |
| Tool calling | no determinado |
| Razonamiento / thinking | no determinado |
| Etiquetas think | no se mencionan en la información disponible |
| Muestreo | no determinado |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura ni el proceso de entrenamiento del modelo subyacente. Lo único deducible es lo que figura en el nombre y en la cadena de derivación: se parte de un modelo Gemma 4 de 31.000 millones de parámetros en variante instruct (`gemma-4-31B-it`) sometido a QAT (cuantización asistida por entrenamiento), que lmstudio-community convierte a GGUF en cuantización Q4_0, y que `loom-port` recompila a programas `.loom` sin modificar el checkpoint.

La aportación técnica de este repositorio no está en el entrenamiento, sino en el runtime: `loom-port` (commit `85a695125d`) genera kernels y un plan de ejecución para el runtime ROCm/hrx-system (commit `cffb8e5e85`), con parámetros de ejecución como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva por adelantado el pool de memoria del preset en lugar de crecimiento elástico). No hay datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF, DPO o técnicas equivalentes.

## Capacidades

- Generación de texto conversacional en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, lo que cubre documentos largos y conversaciones extensas.
- Salidas acotadas a 4.096 tokens por respuesta según el preset.
- Atención a un único stream simultáneo (concurrencia 1): no soporta por diseño tandas de peticiones en paralelo.
- Tool calling: no determinado. El paquete no declara soporte ni ausencia de function calling, por lo que debe validarse antes de usarlo.
- Modo de razonamiento / thinking: no determinado; no hay constancia en la información de etiquetas think ni de control de esfuerzo de razonamiento («reasoning effort» figura como no aplicable).
- Capacidades del modelo upstream no expuestas en Loom: entrada de imagen y entrada/salida de audio no están soportadas por este runtime.
- Decodificación especulativa: no aplicable, al no existir cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Capacidades multilingües: no disponibles; la model card no enumera idiomas.

## Casos de uso

- Servicio local de chat sobre GPU AMD Strix Halo: mediante `loom-serve` o Lemonade se levanta un endpoint compatible con OpenAI en `127.0.0.1:8080`, lo que permite conectar clientes existentes (SDK de OpenAI, LM Studio, scripts con `curl`) sin adaptar el código.
- Asistencia sobre documentos de hasta 40k tokens: el modelo admite prompts de 32k tokens de contexto (medido: 196,8 tok/s de prefill a 32k), adecuado para resumir o responder preguntas sobre informes extensos en una sola pasada.
- Evaluación comparativa de runtimes: el paquete incluye mediciones frente a llama.cpp ROCm con el mismo GGUF y la misma máquina, por lo que sirve para decidir entre motores en despliegues sobre Strix Halo.
- Prototipado de aplicaciones de agentes con reserva de memoria fija: `--pool_backing=fixed` y la espera activa hacen predecible el consumo de recursos en entornos donde no se toleran picos por crecimiento elástico del pool, siempre que la aplicación se ajuste a una petición concurrente.
- Integración en pipelines de generación de texto por lotes secuenciales: con 10,0 tok/s de decode en contexto corto y 334,5 tok/s de prefill en documentos de 1k, es viable para tareas de generación por lotes donde el rendimiento no exige decodificación especulativa.
- Base para desarrollo sobre ROCm/hrx-system: al tratarse de un borrador, es útil para equipos que quieran validar el runtime Loom contra el GGUF QAT y contribuir evidencia a los criterios de corrección (`kernel_tests`, `golden`, `compare`, `kl`), que actualmente figuran como «sin evidencia».

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Sí hay mediciones de rendimiento del runtime frente a llama.cpp ROCm (`llamacpp-rocm/b1415`) con el mismo GGUF, en runners AMD DevLab Dispatch Strix Halo a 85 W de límite de potencia, medidas el 23 de diciembre de 2026 (mediana de 3 sesiones; margen dentro de ±3 % se considera empate):

| Métrica | Loom | Margen frente al mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 10,0 | -15 % |
| Decode tok/s, contexto de 2k | 9,6 | -9 % |
| Decode tok/s, contexto de 32k | 8,3 | -8 % |
| Prefill tok/s, documento de 1k | 334,5 | +8 % |
| Prefill tok/s, documento de 2k | 338,7 | +5 % |
| Prefill tok/s, documento de 8k | 302,5 | -2 % |
| Prefill tok/s, documento de 16k | 256,0 | -5 % |
| Prefill tok/s, documento de 32k | 196,8 | -9 % |
| Decode agregado, 4 streams | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Condiciones de la medición: llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1` y valores por defecto del build; Loom con el preset del paquete y espera activa; sin barrido de ajustes en ninguno de los dos motores; sin drafting en ninguno; Loom cronometrado por el cliente y llama.cpp por su servidor. La roofline no se calculó. Las mediciones de 4 streams no se registraron y, en la tabla de capacidades, la decodificación especulativa aparece como «no determinada» en muestreo.

Estado de las pruebas de corrección: `kernel_tests`, `golden`, `compare` y `kl` figuran todos como «sin evidencia» (no hay evidencia de haber ejecutado los tests de kernels, la referencia dorada de llama.cpp, la comparación de salida greedy ni la divergencia KL).

## Requisitos de hardware

- GPU: AMD Strix Halo con ROCm; las mediciones se hicieron en runners AMD DevLab Dispatch (perfil de 85 W, runner X2-LA03-S04-D01). No se declara soporte para otras GPU AMD, NVIDIA o Apple.
- VRAM: no disponible. El repositorio declara 0,0 GB y no se publica huella de memoria del preset; con un checkpoint de 31B en Q4_0 más 40.960 tokens de contexto, el consumo real debe medirse en la máquina objetivo.
- Cabe en GPU de consumo: no disponible como declaración explícita; la única plataforma validada es Strix Halo con ROCm.
- Despliegue: `loom-serve` compilado desde `loom-port` en el commit `85a695125d` (con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`) o, en su defecto, `pipx install "hrx-loom[hf]==0.3.0"` para descargar el paquete; Lemonade (`lemonade pull ...`) está mencionado en el arranque rápido pero la propia model card advierte de que las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir todavía estos programas.
- Límites del servidor: 1 petición concurrente, 40.960 tokens de contexto por petición y 4.096 tokens máximos de salida.
- Throughput y latencia: 10,0 tok/s de decode en contexto corto, 9,6 tok/s a 2k, 8,3 tok/s a 32k; prefill entre 338,7 tok/s (2k) y 196,8 tok/s (32k). La latencia por petición no se publica.
- Ajuste de rendimiento: `completion_spin_ns=4294967295` activa la espera activa (consume CPU mientras la GPU trabaja) y las mediciones publicadas usan ese valor; `--pool_backing=fixed` compromete la memoria del pool por adelantado.
- No hay backend llama.cpp, vLLM ni TGI para estos programas `.loom`; llama.cpp solo aparece como referencia comparativa sobre el GGUF original, no sobre el paquete Loom.

## Comparativa con modelos similares

| Aspecto | Este paquete (Loom, Q4_0) | GGUF original (`lmstudio-community/gemma-4-31B-it-QAT-GGUF`) | llama.cpp ROCm sobre el mismo GGUF | hrx-loom 0.3.0 / Lemonade publicados |
|---|---|---|---|---|
| Tipo de artefacto | Programas `.loom` + `model.json` | Checkpoint GGUF Q4_0 | Ejecución del GGUF con llama.cpp | Runtime publicado |
| Plataforma | AMD ROCm / Strix Halo | No disponible en esta ficha | CPU/GPU con backend ROCm o Vulkan | AMD ROCm |
| Contexto | 40.960 tokens por petición | No disponible en esta ficha | 65.536 en la medición (`-c 65536`) | No disponible |
| Concurrencia | 1 petición | No disponible en esta ficha | 1 slot (`-np 1`) en la medición | No disponible |
| Decode (prompt corto) | 10,0 tok/s | No disponible en esta ficha | Superior en un 15 % | No puede servir estos programas |
| Prefill (documento de 1k) | 334,5 tok/s | No disponible en esta ficha | Inferior en un 8 % | No puede servir estos programas |
| Decodificación especulativa | No aplicable | No disponible en esta ficha | No aplicada | No disponible |
| Licencia | MIT | No disponible en esta ficha | No aplicable | Licencia del runtime |
| Estado | Borrador de runtime | Checkpoint estable | Build de referencia | No compatible |

No se dispone de datos de otros modelos de 31B para comparar calidad, parámetros activos ni rendimiento en esta información.

## Limitaciones y advertencias

- Borrador de runtime: los programas se compilaron contra `loom-port` `85a695125d` y `hrx-system` `cffb8e5e85`; las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servirlos. Sin un build propio de `loom-serve` el paquete es inutilizable.
- Sin pruebas de corrección: `kernel_tests`, `golden`, `compare` y `kl` figuran como «sin evidencia», por lo que no hay garantía publicada de que las salidas coincidan con la referencia de llama.cpp en el GGUF original. Conviene validar la corrección antes de usar el paquete en producción.
- Concurrencia limitada a 1 petición: no es adecuado para servicios multiusuario sin encolar por fuera del servidor.
- Capacidades multimodales ausentes en Loom: la entrada de imagen y el audio, presentes en el modelo upstream, no están soportadas por este runtime.
- Tool calling, modo de razonamiento y muestreo: marcados como «no determinados»; no se debe asumir su funcionamiento en agentes o pipelines con function calling.
- Decodificación especulativa no aplicable: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, de modo que no hay margen para acelerar la decodificación por esa vía.
- Rendimiento de decodificación por debajo de llama.cpp (entre un 8 % y un 15 % menos en las filas medidas), aunque el prefill mejora hasta un 8 % en documentos de 1k y 2k.
- Hardware restringido: solo validado en AMD Strix Halo con ROCm a 85 W; no hay mediciones en otras GPU ni en CPU.
- `completion_spin_ns=4294967295` consume CPU mientras hay trabajo en GPU; en máquinas compartidas esto puede degradar otras cargas.
- Licencia MIT declarada en este repositorio, pero la licencia del modelo base y la del GGUF de lmstudio-community no se detallan en la información proporcionada; deben verificarse antes de un uso comercial.
- Sesgos y riesgo de alucinación: no hay información específica en la documentación proporcionada; al ser un modelo instructivo de propósito general, son aplicables las precauciones habituales.
- Idiomas: no disponibles; no se puede confirmar el soporte de castellano ni de otros idiomas.
- Tamaño del repositorio declarado como 0,0 GB, lo que contradice el contenido descrito (programas `.loom` y `model.json`); conviene verificar el contenido real antes de la descarga.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-31B-it-QAT-loom
- Modelo base (GGUF QAT): https://huggingface.co/lmstudio-community/gemma-4-31B-it-QAT-GGUF
- Herramienta de generación loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia en DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/51264111379
- `info.json` con throughput y fuentes de medición: https://huggingface.co/loom-draft/lmstudio-community-gemma-4-31B-it-QAT-loom/blob/main/info.json
