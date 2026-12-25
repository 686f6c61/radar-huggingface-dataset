# companyjupiter/Gemma4-26B-A4B-3bit-Android-CPU

## Resumen

Jupiter Offline 26B — Android ARM64 CPU Edition es una distribucion cuantizada a 3 bits del modelo Gemma 4 26B-A4B en su variante instruct, empaquetada por la comunidad (Team Jupiter) para inferencia 100 % local sobre CPU ARM64 en dispositivos Android. El modelo base es una arquitectura MoE de 26.000 millones de parametros totales con aproximadamente 4.000 millones activos por token, lo que le permite mantener calidad de un modelo grande con el coste de computo de uno pequeno.

El paquete no depende de runtimes externos: incluye binarios estaticos ARM64 PIE de unos 2 MB, pesos en un formato propio troceado (`model.ex`, `model.cm`, `model.emb`, `model.head`) y carga los expertos MoE por `mmap` bajo demanda. Segun el autor, alcanza entre 5,3 y 8,5 tok/s en un Galaxy S21 5G (8 GB de RAM, Exynos 2100) con un pico de 3,69 GB de RAM, y entre 9,4 y 11,94 tok/s en un Galaxy S26 (12 GB, Exynos 2600) con 5,87 GB de pico.

Su relevancia radica en que demuestra inferencia de un MoE de 26B en telefonos de hace cinco anos sin NPU, GPU ni red, un escenario historicamente reservado a modelos de 1-3B. La distribucion se publica bajo Apache 2.0, aunque el autor declara explicitamente que no es un build oficial de Google ni esta respaldado por el fabricante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma 4 26B-A4B), 30 capas con expertos y ruta compartida (shared MLP) |
| Parametros totales | 26B |
| Parametros activos | ~4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit empaquetado propio para expertos MoE; 4-bit para atencion y shared MLP |
| Idiomas soportados | no disponible (la model card solo verifica salidas en coreano e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario troceado: `model.ex` (expertos, 5,74 GB), `model.cm` (shared MLP + atencion + normas/router, 1,88 GB), `model.emb` (embeddings atados, 739 MB), `model.head` (cabeza de 64K, 262 KB), `model.idx` (91 KB), `model.voc` (9 MB). No usa safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 26B-A4B-it, un transformer de mezcla de expertos con 26B de parametros totales y ~4B activos por token. La distribucion de Team Jupiter replica la estructura en 30 capas de expertos con K=80 expertos por capa, mas una MLP compartida y las proyecciones de atencion. Los expertos se almacenan en un formato 3-bit empaquetado a medida y se mapean en memoria bajo demanda (`mmap`), de modo que solo se cargan en RAM los expertos que el router activa en cada token; esa es la clave para que un paquete de 8,38 GB en disco se ejecute con 3,69 GB de pico en un telefono de 8 GB.

La atencion, las normas y el router van en 4-bit dentro de `model.cm`, y los embeddings estan atados a la cabeza de salida con un vocabulario de 64K tokens. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card original de Google, que no se incluye en el repositorio. El autor tampoco documenta tecnicas de decodificacion especulativa: los benchmarks se miden explicitamente sin drafter.

## Capacidades

- Generacion de texto autoregresiva en coreano e ingles, con salidas verificadas ("대한민국의 수도는 서울입니다." y "The capital of South Korea is Seoul.").
- Inferencia de razonamiento y conocimiento general heredada del modelo base Gemma 4 26B-A4B-it; no hay benchmarks publicados en este repositorio que lo cuantifiquen.
- Ejecucion completamente offline: los binarios no contienen simbolos de red ni de telemetria, por lo que no hay dependencia de API en la nube.
- Empaquetado con verificación criptografica: `SHA256SUMS.txt` y firma Ed25519 (`SHA256SUMS.txt.sig`) con signer `release@teamjupiter.local` y namespace `tj-26b-public-release`.
- Soporte de tool calling, agentes, multilingueismo amplio, vision y modo thinking: no disponible en la informacion proporcionada.
- No se documenta soporte para NPU ni GPU: el build es exclusivamente ARM64 CPU con instrucciones `dotprod` (Exynos 2100) o `i8mm` (Exynos 2600).

## Casos de uso

- Asistente personal offline en telefono: el paquete carga en 5,5-7,2 s y genera a 5-12 tok/s con 3,7-5,9 GB de pico, lo que permite mantener un asistente conversacional en un dispositivo de 8 GB sin consumo de datos ni coste por token en la nube.
- Redaccion y resumen en entornos sin conectividad: periodistas, tecnicos de campo o personal de ONG en zonas con cobertura intermitente pueden generar borradores, resumir notas o traducir EN/KO sin enviar contenido sensible a terceros.
- Privacidad por diseno (RGPD): al no existir simbolos de red en los binarios, los datos del usuario no salen del dispositivo, lo que simplifica el cumplimiento en aplicaciones que tratan datos personales o clinicos.
- Verificacion de integridad en cadena de suministro: los pasos `ssh-keygen -Y verify` documentados permiten a un equipo de seguridad auditar que el binario instalado corresponde a la firma publicada antes de desplegarlo en parque movil corporativo.
- Prototipado de aplicaciones moviles con LLM: desarrolladores Android que quieran integrar generacion de texto en una app sin backend pueden partir de este paquete como referencia de empaquetado, carga `mmap` y cuantizacion 3-bit de un MoE.
- Evaluacion academica de inferencia on-device: el benchmark comparativo S21 vs S26 (sin NPU, sin GPU, sin drafter) sirve como linea base reproducible para medir el efecto de `dotprod` frente a `i8mm` y del numero de nucleos grandes en el throughput.
- Distribucion de modelos en dispositivos reacondicionados: con un pico de 3,69 GB en 8 GB de RAM, el modelo es viable en telefonos de 2021, ampliando la vida util de flotas de dispositivos heredados para tareas de asistencia sin renovacion de hardware.

## Benchmarks y rendimiento

| Dispositivo | RAM / SoC | Carga del modelo | Tokens/s (KO/EN) | RAM pico (`VmHWM`) | Termica |
|---|---|---:|---:|---:|---:|
| Galaxy S21 5G (2021) | 8 GB · Exynos 2100 (`dotprod`, 4 nucleos grandes) | 5,52 s | 5,3 – 8,5 | 3,69 GB (0 OOM) | 20,9 → 23,2 °C |
| Galaxy S26 (2026) | 12 GB · Exynos 2600 (`i8mm`, 7 nucleos grandes) | 7,19 s | 9,4 – 11,94 | 5,87 GB (`majflt=4` en caliente) | 28,3 → 30,0 °C |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las cifras anteriores miden exclusivamente velocidad de decodificacion y consumo de memoria en dos dispositivos concretos, en CPU pura, con 0 % NPU y 0 % GPU.

## Requisitos de hardware

- RAM: minimo funcional de 8 GB totales en el dispositivo; el proceso alcanza 3,69 GB de pico en el S21 y 5,87 GB en el S26. El paquete ocupa 8,38 GB en disco.
- SoC: exclusivamente ARM64 con extensiones que el binario aproveche (`dotprod` en Exynos 2100, `i8mm` en Exynos 2600). No hay build para x86-64, NPU ni GPU.
- GPU recomendadas: no aplica; el paquete no usa GPU ni NPU.
- Despliegue: binarios estaticos ARM64 PIE de ~2 MB con cero dependencias externas. No se ofrece integracion con vLLM, llama.cpp, Ollama ni TGI, ya que el formato de pesos es propio y no GGUF ni safetensors.
- Latencia y throughput: carga de 5,52 s e inferencia de 5,3-8,5 tok/s en Exynos 2100; carga de 7,19 s e inferencia de 9,4-11,94 tok/s en Exynos 2600.
- Almacenamiento: ~8,4 GB libres para el repositorio completo, mas espacio temporal durante la descompresion.
- Termica: incremento de 2,3 °C en el S21 y 1,7 °C en el S26 durante las pruebas del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jupiter Offline 26B (este) | 26B totales / ~4B activos | Formato propio 3-bit MoE + 4-bit atencion | CPU ARM64 Android, offline | Apache 2.0 | Hugging Face, binarios firmados Ed25519 |
| Gemma 4 26B-A4B-it (modelo base) | 26B totales / ~4B activos | safetensors sin cuantizar | GPU/servidor via runtime estandar | no disponible en esta informacion | Google |
| Alternativas on-device de ~3B densos | ~3B | GGUF / otros | CPU movil via llama.cpp | variadas | amplia |

La comparativa con otros empaquetados Android de MoE o con modelos de ~3B densos no esta documentada en la informacion disponible: no se ofrecen datos de un tercer modelo concreto para contrastar throughput, memoria ni calidad. Hiperparametros como longitud de contexto y licencia del modelo base de Google tampoco aparecen en el repositorio.

## Limitaciones y advertencias

- Build no oficial: el autor declara explicitamente que Team Jupiter no esta afiliado ni respaldado por Google LLC ni por Samsung Electronics; "Gemma" es marca de Google.
- Licencia: el repositorio declara Apache 2.0 sobre unos pesos derivados de `google/gemma-4-26B-A4B-it`. Es responsabilidad del usuario verificar que los terminos de la licencia original de Gemma lo permiten para su caso de uso, especialmente en produccion comercial.
- Plataforma unica: solo ARM64 CPU Android. No hay builds para servidor, escritorio, GPU ni NPU, ni exportacion a GGUF/safetensors para usar en vLLM, llama.cpp u Ollama.
- Idiomas verificados: solo coreano e ingles en las pruebas del autor. No hay evaluaciones multilingues ni de calidad frente al modelo base, por lo que el impacto de la cuantizacion 3-bit en exactitud no esta medido.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones de sesgo, toxicidad ni tasa de alucinacion; al tratarse de una cuantizacion agresiva sobre un MoE, la degradacion de calidad puede variar segun la tarea.
- Longitud de contexto: no disponible; no puede planificarse un caso de uso con ventanas largas sin verificarla en el propio dispositivo.
- Rendimiento modesto: 5-12 tok/s limita la experiencia a respuestas cortas o streaming; no es adecuado para generacion de documentos largos ni para cargas concurrentes.
- Confianza en el binario: las pruebas se hicieron en dos dispositivos concretos (Galaxy S21 5G y S26). En otros SoC ARM64 el rendimiento y el uso de memoria pueden diferir, y el usuario debe ejecutar la verificacion de firma antes de instalar.
- Formato de pesos propietario: imposibilita la interoperabilidad con el ecosistema estandar y ata el despliegue a los binarios del autor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/companyjupiter/Gemma4-26B-A4B-3bit-Android-CPU
- Showcase y benchmarks del autor: https://teamjupiter-deck.vercel.app
- Pagina del proyecto: https://jupiter-offline.vercel.app
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base citado en la model card: `google/gemma-4-26B-A4B-it` (sin enlace directo en la informacion proporcionada)
- Paper, blog tecnico y demos adicionales: no disponible
