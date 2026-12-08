# Ar5en1c/YouxAI-Qwen3.5-2B-Drafter-EAGL1

## Resumen

YouxAI-Qwen3.5-2B-Drafter-EAGL1 es una cabeza drafter de tipo EAGLE para decodificacion especulativa sobre el modelo Qwen3.5-2B, desarrollada por YouxAI Labs (autor Ar5en1c). No es un modelo generativo autonomo, sino un componente auxiliar de unos 25,93 MiB que predice tokens candidatos para acelerar la inferencia del modelo objetivo sin alterar su distribucion de salida. Su proposito concreto es acelerar Qwen3.5-2B en un motor de inferencia WebGPU que se ejecuta en el navegador, lo que la convierte en una pieza poco habitual dentro del ecosistema: entrenada contra los estados ocultos de los pesos cuantizados a 4 bits que usa dicho motor, no contra caracteristicas en bf16.

El checkpoint por defecto es `qwen35-2b-w19a-bal-v8k.eagl1`, con vocabulario de borrador caliente de 8.192 tokens, hasta 4 pasos de borrador y pesos en 4 bits con escalas f16. Se distribuye bajo licencia Apache-2.0 y esta pensada para emparejarse con los pesos objetivo publicados en `Ar5en1c/YouxAI-Qwen3.5-2B-WebGPU`. El repositorio mide 0,1 GB e incluye dos ficheros del mismo tamano (el actual `w19a-bal` y el anterior `w12a`).

Su relevancia actual reside en que demuestra aceleraciones medibles (1,70x de media en Apple M1 con Chrome) manteniendo salidas identicas al decodificado greedy simple, un requisito critico para que la decodificacion especulativa sea aceptable en produccion. Es una pieza de infraestructura, no un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza drafter EAGLE (transformer ligero sobre estados ocultos del objetivo) |
| Parametros totales | no disponible (fichero de 27.190.992 bytes, 25,93 MiB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 4096 tokens en el ejemplo de uso del motor (`maxContext: 4096`) |
| Tipos de cuantizacion | pesos en 4 bits por grupos de 32 con escalas f16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | EAGL1 (cabecera de 12 bytes, cabecera JSON y payload alineado a 16 bytes) |
| Dimension oculta | 2048 |
| Dimension intermedia | 1024 |
| Vocabulario de borrador | 8.192 tokens calientes |
| Pasos de borrador | hasta 4 |
| Modelo base | Qwen/Qwen3.5-2B |
| Vocabulario del mapa borrador-objetivo | 248.320 ids originales de Qwen3.5 |

## Arquitectura y entrenamiento

El drafter sigue el esquema EAGLE: una red pequena que consume los estados ocultos del modelo objetivo y propone varios tokens candidatos por paso, que el modelo grande verifica en paralelo. La cabeza tiene dimension oculta 2048 e intermedia 1024, con un vocabulario de borrador reducido a 8.192 tokens calientes y hasta 4 pasos de borrador. Los pesos se exportan en 4 bits por grupos de 32 con escalas f16. El mapa de tokens del borrador al objetivo usa los 248.320 ids originales de Qwen3.5, de modo que el fichero funciona con los pesos de vocabulario de 140K del repositorio objetivo sin remapeo.

El entrenamiento es notablemente especifico: el checkpoint `w19a-bal` se inicializo en caliente desde `w12a_v8k`, que a su vez se entreno contra un objetivo afinado anterior (`v64k-w8e`). Para `w19a-bal` se reutilizaron las filas de los 6.399 ids calientes compartidos con `w12a_v8k` y se entreno sobre 1.914.476 tokens de transcripciones auto-destiladas del objetivo `v140k-broad` sin LoRA, cubriendo las 8.100 indicaciones de entrenamiento y equilibrando el muestreo entre JSON, matematicas, codigo y prosa. La funcion de perdida combina rollout de K=1 a 4 con KL, 0,5 de entropia cruzada y 0,3 de perdida coseno sobre caracteristicas. Las caracteristicas del profesor se extrajeron de los pesos desquantizados del motor en fp32, no de bf16, lo que alinea el drafter con la precision real de inferencia.

## Capacidades

- Decodificacion especulativa: predice tokens candidatos para Qwen3.5-2B y acelera la generacion manteniendo salidas identicas al decodificado greedy (12 de 12 pares con el mismo SHA-256 en las pruebas del autor).
- Generacion estructurada: mayor aceptacion de borradores en salidas JSON, matematicas y codigo que en prosa abierta.
- Ajuste dinamico del numero de pasos de borrador (K configurable; el autor recomienda K=2 en M1).
- Integracion con motor WebGPU en navegador mediante `attachEagle` y `decodeEagleModel` de la libreria `youxai-webgpu`.
- Reutilizacion de estados ocultos (`reuseHidden: true`) para reducir computo.
- No soporta tool calling, agentes, vision ni audio por si misma: esas capacidades dependen del modelo objetivo Qwen3.5-2B.
- Capacidades multilingues: no disponibles en la informacion proporcionada (heredadas del objetivo).

## Casos de uso

- Aceleracion de inferencia en navegador: desplegar Qwen3.5-2B en una aplicacion web con WebGPU y usar el drafter para subir de ~47 a ~81 tok/s en Apple M1, mejorando la experiencia de chat sin servidor.
- Generacion de JSON en cliente: en tareas de extraccion o formateo estructurado, el drafter alcanza 1,85x de aceleracion y tau de 2,18, ideal para asistentes que devuelven objetos JSON.
- Razonamiento matematico interactivo: con 2,04x de aceleracion y tau de 2,38 en prompts matematicos, adecuado para tutores o calculadoras paso a paso en el navegador.
- Asistencia de codigo en el editor: 1,73x en prompts de codigo permite autocompletado con menor latencia percibida en entornos web o extensiones.
- Demos y prototipos sin infraestructura: ejecutar el modelo completo en el cliente elimina costes de servidor y reduce la exposicion de datos, adecuado para pruebas de concepto.
- Investigacion en decodificacion especulativa: sirve como referencia reproducible (con recibos de benchmark y SHA-256) para estudiar el impacto de K, la cuantizacion y el equilibrio de dominios en la tasa de aceptacion.
- Evaluacion de motores WebGPU: util para comparar el rendimiento de motores de inferencia en navegador frente a alternativas nativas, con metricas publicadas y verificables.

## Benchmarks y rendimiento

Medido en Apple M1, Chrome 158, K=2, greedy, con pesos `qwen3.5-2b-g32-d8-v140k-broad` y rondas residentes en GPU (`gpuResident: 2, gpuResidentDepth: 2`), cuatro prompts de demo, 3 rondas, con bateria y sin modo de bajo consumo:

| Prompt | Sin drafter (tok/s) | Con `w19a-bal` (tok/s) | Aceleracion | tau |
|---|---:|---:|---:|---:|
| JSON | 46,83 | 86,63 | 1,85x | 2,18 |
| Matematicas | 46,81 | 95,32 | 2,04x | 2,38 |
| Codigo | 48,37 | 83,84 | 1,73x | 2,11 |
| Prosa | 48,32 | 57,15 | 1,18x | 1,43 |
| Media | 47,58 | 80,73 | 1,70x | no disponible |

El fichero anterior `w12a` midio 76,05 tok/s de media (47,71 sin drafter, 1,59x) en una sesion separada con corriente alterna, tambien con 12 de 12 salidas exactas. K=3 resulto mas lento que K=2 en M1 con el fichero anterior. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el drafter no se evalua como modelo generativo autonomo.

## Requisitos de hardware

- VRAM adicional: el fichero ocupa 25,93 MiB, por lo que el coste de memoria es despreciable frente al modelo objetivo.
- GPU probada: Apple M1 con Chrome 158 y WebGPU. No hay datos publicados para GPU de escritorio.
- GPU recomendadas: no disponible; el autor solo documenta M1. Cualquier GPU con soporte WebGPU estable podria ejecutarlo, pero sin cifras verificadas.
- Cabe en GPU de consumo: si, al ser un componente de 26 MiB; el limite real lo marca el modelo objetivo Qwen3.5-2B y el soporte WebGPU del navegador.
- Opciones de despliegue: motor `youxai-webgpu` (TypeScript, Apache-2.0). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que el formato EAGL1 es propio del motor.
- Latencia y throughput: 80,73 tok/s de media en M1 con K=2 (frente a 47,58 sin drafter); el rendimiento depende del dominio del texto.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Aceleracion publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YouxAI-Qwen3.5-2B-Drafter-EAGL1 | Drafter EAGLE para WebGPU | no disponible (26 MiB) | 4096 | 1,70x en M1 | Apache-2.0 | Hugging Face |
| YouxAI drafter `w12a` (version anterior) | Drafter EAGLE para WebGPU | no disponible (26 MiB) | 4096 | 1,59x en M1 | Apache-2.0 | Hugging Face |
| Drafters EAGLE genericos para Qwen | Drafter EAGLE | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos publicados de otros drafters EAGLE especificos para Qwen3.5-2B en WebGPU que permitan una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere Qwen3.5-2B y el motor `youxai-webgpu`; no funciona con vLLM, llama.cpp ni otros runners sin adaptacion del formato EAGL1.
- La aceleracion depende del texto: en prosa abierta baja a 1,18x (tau 1,43), frente a 1,85-2,04x en JSON, matematicas y codigo.
- Solo hay mediciones publicadas en Apple M1 con Chrome 158; el rendimiento en otras GPU o navegadores no esta documentado.
- Entrenado contra pesos cuantizados a 4 bits concretos (`v140k-broad`); usarlo con otros pesos o precisiones puede degradar la tasa de aceptacion.
- K=3 fue mas lento que K=2 en M1 con el fichero anterior; no se garantiza que configuraciones mayores de K mejoren el rendimiento.
- Riesgo de alucinacion: no aplica directamente, ya que las salidas verificadas coinciden con el decodificado greedy del objetivo; el riesgo reside en el modelo base.
- Sesgos: no documentados; heredados del modelo objetivo y de los datos sinteticos y publicos de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo Qwen3.5-2B.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema muy reducido y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ar5en1c/YouxAI-Qwen3.5-2B-Drafter-EAGL1
- Pesos objetivo (WebGPU): https://huggingface.co/Ar5en1c/YouxAI-Qwen3.5-2B-WebGPU
- Motor WebGPU (Apache-2.0): https://github.com/Ar5en1c/youxai-webgpu
- Demo en vivo: https://ar5en1c.github.io/youxai-webgpu/demo/
- Recibos de benchmark: https://ar5en1c.github.io/ai-receipts/
- Recibo wave0 (M1, `w19a-bal`): https://github.com/Ar5en1c/youxai-webgpu/blob/main/demo/public/receipts/wave0-m1-engine-shootout-v140k-broad-w19abal.summary.json
- Recibo lane17a (M1, `w12a`): https://github.com/Ar5en1c/youxai-webgpu/blob/main/demo/public/receipts/lane17a-m1-engine-shootout-v140k-broad.summary.json
- YouxAI: https://youxai.app
