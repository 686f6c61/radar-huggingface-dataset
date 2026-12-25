# L3Digital/Hy4.1-flash-Unbound-v1.0-Q8_0-Basalt

## Resumen

Hy4.1-flash-Unbound-v1.0-Q8_0-Basalt es un empaquetado en formato Basalt, con expertos enrutados cuantizados a 8 bits (Q8_0), de Hy4.1-flash-Unbound-v1.0, una edicion sin censura realizada por nokeep labs sobre el modelo Hy4.1-flash de Tencent. El modelo original es un mixture-of-experts de 220.000 millones de parametros (64.000 millones en una tabla de lookup, 12.000 millones activos segun la model card de Tencent) con 42 capas y capacidad nativa de leer texto e imagenes. La conversion la firma L3Digital y no cuenta con el respaldo de Tencent, nokeep labs ni del autor del motor Basalt.

El paquete se distribuye como un unico archivo de 231,3 GB que incluye tanto el modelo de texto como el codificador de vision, pero no incluye el drafter DFly2.1 (el convertidor de Basalt 0.11.0 no lo acepta). Requiere una GPU NVIDIA Blackwell, un motor Basalt compilado con la familia `hy4flash` y suficiente RAM de sistema para alojar los expertos que no caben en VRAM. Con una tarjeta de 96 GB y un limite de contexto de 262.144 tokens, el autor midio 92,1 GiB de VRAM y 68,2 GiB de RAM de host tras la carga.

Su relevancia es acotada: se trata de una cuantizacion de terceros de un modelo experimental, sin benchmarks de precision ni de velocidad publicados, con una divergencia KL media de 0,642 frente al original de Tencent en texto neutro. Resulta util para quienes ya trabajan con el ecosistema Basalt y necesitan ejecutar el modelo en Blackwell, pero no como referencia de rendimiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) con 42 capas; incluye tabla de lookup (Engram) y codificador de vision |
| Parametros totales | 220.000 millones (64.000 millones en la tabla de lookup) |
| Parametros activos | 12.000 millones (segun la model card de Tencent) |
| Longitud de contexto | 1.048.576 tokens nativos; servido en este paquete a 262.144 tokens |
| Tipos de cuantizacion | Expertos enrutados en Q8_0; resto de tensores en los mismos bytes que el original BF16 |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (etiquetada como `other` en Hugging Face) |
| Formato de pesos | Basalt (archivo unico `.basalt`, 231.341.173.763 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 42 capas, 220.000 millones de parametros totales, 64.000 millones en una tabla de lookup y 12.000 millones activos. Incorpora un codificador de vision que permite entrada image-text-to-text. La edicion de nokeep labs modifica 297 de 1.964 tensores respecto al original de Tencent: las proyecciones de salida de atencion (`o_proj`) en las 42 capas con un cambio tipico del 2,9 %, las demas proyecciones de atencion (`q_a`, `q_b`, `kv_a`, `kv_b`) con cambios del 0,7 al 1,3 %, las matrices de entrada y salida de los expertos enrutados en 29 de 41 capas con cambios del 3,6-3,7 %, y la down-projection de los expertos compartidos en 29 de 41 capas con un 3,4 %. Los expertos enrutados, la tabla Engram y el codificador de vision se mantienen sin cambios en las muestras comparadas.

La conversion a Basalt se realizo en dos pasos: primero `convert_hf_to_gguf.py` de llama.cpp genero un GGUF BF16 para el texto y otro para el codificador de vision; despues se aplico la cuantizacion Q8_0 a los expertos enrutados. No se realizo calibracion ni edicion adicional por parte de L3Digital. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo original. El drafter DFly2.1 de Hy4.1-flash no esta incluido; Basalt utiliza unicamente prompt lookup para decodificacion especulativa cuando el texto se repite.

## Capacidades

- Generacion de texto en modo estandar y en modo de razonamiento con etiquetas think (verificado por el autor).
- Llamadas a herramientas (tool calling) verificadas.
- Vision image-text-to-text: tres comprobaciones simples superadas segun el autor.
- Capacidad multimodal de entrada (texto e imagen), con codificador de vision incluido en el paquete.
- Contexto largo: se probo un prompt de 130.982 tokens.
- Edicion sin censura (uncensored), orientada a reducir rechazos, aunque el recuento de rechazos estaba en curso en el momento de publicar la model card.
- Capacidades multilingues: no disponible.
- Soporte de agentes y razonamiento multi-paso: no verificado de forma especifica en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo admite prompts de hasta 262.144 tokens en este paquete, lo que permite procesar contratos, informes o expedientes completos con figuras incrustadas en una sola pasada. Es adecuado por su ventana nativa de 1.048.576 tokens, aunque el limite practico depende de la VRAM disponible.
- Asistentes de investigacion sobre literatura tecnica: combinando vision y contexto largo, puede resumir articulos con graficos y tablas y responder preguntas cruzadas entre multiples documentos.
- Generacion de codigo asistida por herramientas: el soporte verificado de tool calling permite integrarlo en flujos donde el modelo invoca funciones externas (ejecucion de tests, consulta a APIs) para tareas de programacion.
- Razonamiento con modo think en tareas de analisis: la capacidad de razonamiento explicito con etiquetas think es util para descomponer problemas complejos antes de responder, aunque no hay benchmarks que cuantifiquen su precision.
- Experimentacion con modelos sin censura: la edicion Unbound reduce rechazos, lo que resulta relevante para investigacion sobre seguridad, red teaming o evaluacion de sesgos, siempre respetando la licencia tencent-hy-license.
- Despliegue en infraestructura Blackwell con memoria heterogenea: el paquete esta pensado para entornos con GPU Blackwell de 96 GB y RAM de host abundante, donde Basalt reparte expertos entre VRAM y RAM del sistema (44 % de los expertos en RAM en la medicion del autor).
- Procesamiento por lotes de imagenes y texto en pipelines internos: el formato de archivo unico y la integracion con Basalt facilitan la carga en servicios propios, siempre que se compile el motor con la familia `hy4flash`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision o velocidad en la informacion disponible. El autor indica explicitamente que no hay benchmarks de precision ni de velocidad de este paquete. Los unicos datos cuantitativos publicados son:

| Metrica | Q8_0 (este paquete) | Q6_K (paquete hermano) |
|---|---:|---:|
| Descarga | 215,5 GiB | 181,9 GiB |
| VRAM tras carga (tarjeta de 96 GB, contexto 262.144, cache FP16) | 92,1 GiB | 92,0 GiB |
| Expertos en RAM junto a esa tarjeta | 65,2 GiB | 31,6 GiB |
| Velocidad escribiendo respuestas cortas en las comprobaciones de setup (mediana) | 73 tokens/s | 92 tokens/s |
| Divergencia KL media frente al original de Tencent en texto neutro | 0,642 | 0,640 |
| Version de Basalt probada | 0.11.0 | 0.11.0 |

El autor senala que en texto neutro las predicciones son claramente peores que las del original, con una divergencia comparable a la del paquete Q6_K, y que no observa diferencia de fidelidad entre Q8_0 y Q6_K en la metrica KL.

## Requisitos de hardware

- VRAM estimada: 92,1 GiB tras la carga en una RTX PRO 6000 Blackwell de 96 GB con contexto de 262.144 tokens y cache FP16; el archivo completo ocupa 231,3 GB.
- GPU recomendadas: NVIDIA Blackwell con al menos 96 GB de VRAM (RTX PRO 6000 Blackwell es la probada). El autor indica que el paquete no cabe en una tarjeta de 96 GB por si solo: con expertos a 8 bits, el 44 % de los expertos (65,2 GiB) se ejecuta desde RAM del sistema.
- GPU de consumo: no cabe en GPUs de consumo; requiere una GPU Blackwell de gama profesional o de centro de datos.
- RAM de sistema: al menos 68,2 GiB de RAM de host tras la carga en la configuracion medida; el paquete Q6_K necesita aproximadamente la mitad (31,6 GiB).
- Opciones de despliegue: motor Basalt compilado con la familia `hy4flash` (probado en la version 0.11.0); el Dockerfile propio de Basalt incluye `all` por defecto. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 73 tokens/s de mediana escribiendo respuestas cortas en las comprobaciones de setup (Q8_0); 92 tokens/s en el paquete Q6_K. Sin datos de latencia.
- Decodificacion especulativa: solo prompt lookup, activado por defecto; sin drafter DFly2.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-Unbound-v1.0-Q8_0-Basalt (este) | 220.000 M totales, 12.000 M activos | 1.048.576 nativos; 262.144 servidos | Basalt, expertos Q8_0, 215,5 GiB | tencent-hy-license | Hugging Face (L3Digital) |
| Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt | 220.000 M totales, 12.000 M activos | 1.048.576 nativos | Basalt, expertos Q6_K, 181,9 GiB | tencent-hy-license | Hugging Face (L3Digital) |
| Hy4.1-flash-Unbound-v1.0-Basalt (nokeep) | 220.000 M totales, 12.000 M activos | no disponible | Basalt, expertos a 4 bits, 146,3 GiB | tencent-hy-license | Hugging Face (nokeepai) |
| Hy4.1-flash-Unbound-v1.0 (BF16 original) | 220.000 M totales, 12.000 M activos | 1.048.576 nativos | BF16 | tencent-hy-license | Hugging Face (nokeepai) |

No hay modelos comparables de otros fabricantes con datos verificables en la informacion proporcionada. Dentro de la misma familia, el Q6_K es mas rapido (92 frente a 73 tokens/s) y necesita menos RAM (31,6 frente a 65,2 GiB) con una fidelidad KL practicamente identica (0,640 frente a 0,642); el paquete de 4 bits de nokeep es el mas pequeno (146,3 GiB).

## Limitaciones y advertencias

- Fidelidad reducida: la divergencia KL media frente al original de Tencent en texto neutro es de 0,642, y el autor afirma que las predicciones son claramente peores que las del original.
- Sin benchmarks de precision ni de velocidad: no hay datos de MMLU, HumanEval, GSM8K ni similares para este paquete.
- Recuento de rechazos incompleto: la edicion es uncensored, pero el numero de rechazos estaba siendo contado en el momento de publicar la model card.
- Validacion parcial: 13 comprobaciones de setup superadas y 2 que no coincidian con lo esperado por el script del autor en relacion con el drafting.
- Sin drafter: la decodificacion especulativa se limita a prompt lookup, lo que penaliza la velocidad frente al modelo original con DFly2.1.
- Requisitos de hardware muy altos: GPU NVIDIA Blackwell obligatoria y mas de 65 GiB de RAM de host en la configuracion medida; no cabe en GPUs de consumo.
- Restricciones de licencia: tencent-hy-license (etiquetada como `other`); es necesario revisar los terminos del archivo LICENSE antes de cualquier uso comercial. La conversion es independiente y no esta respaldada por Tencent, nokeep labs ni el autor de Basalt.
- Idiomas soportados no disponibles: no se puede confirmar el rendimiento multilingue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modo uncensored puede aumentar la probabilidad de respuestas no filtradas.
- Compatibilidad de motor: requiere Basalt compilado con la familia `hy4flash`; otras herramientas de inferencia no estan soportadas segun la informacion disponible.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q8_0-Basalt
- Modelo base (nokeepai): https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0
- Web de nokeep: https://nokeep.ai
- Motor Basalt: https://github.com/jesdga95/basalt
- Paquete Q6_K hermano: https://huggingface.co/L3Digital/Hy4.1-flash-Unbound-v1.0-Q6_K-Basalt
- Paquete de 4 bits de nokeep: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0-Basalt
- Paquete de 4 bits de otra edicion sin censura: https://huggingface.co/L3Digital/Hy4.1-flash-abliterated-GPTQ-NVFP4-Basalt
- Coleccion de paquetes Basalt de L3Digital: https://huggingface.co/collections/L3Digital/l3digital-basalt-model-packs-6b26c418c84a04a63bc61e29
- Perfil del autor: https://huggingface.co/L3Digital
