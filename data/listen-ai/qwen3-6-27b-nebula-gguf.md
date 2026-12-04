# Listen-AI/Qwen3.6-27B-Nebula-GGUF

## Resumen

Qwen3.6-27B-Nebula-GGUF es una cuantizacion personalizada del modelo Qwen3.6-27B publicada por ListenAI, orientada especificamente a la inferencia sobre la plataforma de hardware Nebula del propio fabricante. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion del modelo base de Qwen Team a un formato GGUF con un esquema de cuantizacion propietario (GPTQ combinado con la cuantizacion Nebula) que emplea pesos INT4 de dos niveles E4M0 con grupo de 32 y activaciones FP16.

El modelo conserva los 27.320.697.856 parametros del Qwen3.6-27B original y se distribuye bajo licencia Apache-2.0, heredada del modelo base. Su interes practico es acotado: sirve para desplegar Qwen3.6-27B en el silicio Nebula de ListenAI con una perdida de calidad muy contenida respecto al baseline FP16, segun los datos del propio autor. Para el resto de plataformas, el formato de cuantizacion propietario limita seriamente la portabilidad.

La relevancia actual radica en que demuestra la viabilidad de comprimir un modelo denso de 27B a 4 bits con degradacion minima en tareas de codigo y conocimiento general, aunque el ecosistema de inferencia compatible queda restringido al llama.cpp adaptado por ListenAI y al runtime de Nebula. El repositorio ocupa 19,7 GB y acumula 776 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3.6-27B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 27.320.697.856 (27B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; la evaluacion MMLU-Pro se ejecuto con 65.536 tokens de contexto |
| Tipos de cuantizacion | INT4 E4M0 de dos niveles, group size 32, desc_act=false, GPTQ + cuantizacion propietaria Nebula (W4A16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un unico fichero Q4K-E4M0 en el directorio gguf/) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3.6-27B de Qwen Team, un transformer denso de 27B parametros. La model card de esta publicacion no detalla la arquitectura interna (numero de capas, atencion, tokenizador) y remite explicitamente al repositorio original de Qwen para esa informacion. Tampoco se documentan los datos de entrenamiento, el numero de tokens, la composicion del corpus ni si hubo fases de RLHF o DPO, ya que ListenAI no reentrena el modelo, solo lo cuantiza.

La innovacion tecnica de esta version es el esquema de cuantizacion: pesos en INT4 con formato E4M0 de dos niveles, tamano de grupo 32 y sin desc_act, aplicado mediante GPTQ y el formato propietario Nebula. Las activaciones se mantienen en FP16. El resultado es un artefacto GGUF de 19,7 GB cuyo metadata identifica la version de cuantizacion 2. El punto critico es que este formato no es compatible con motores GGUF estandar: requiere el llama.cpp adaptado por ListenAI y el runtime y driver de Nebula.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen3.6-27B.
- Generacion y comprension de codigo en Python, C++, Java y JavaScript, con resultados medidos en Pass@1 sobre 656 muestras.
- Razonamiento y conocimiento general en 14 dominios academicos y profesionales (biologia, derecho, matematicas, fisica, ingenieria, etc.), evaluado con MMLU-Pro.
- Razonamiento matematico: el dominio de matematicas es el de mayor precision en la evaluacion (0,9393 en la version E4M0).
- Capacidad de contexto largo: la evaluacion se ejecuto con 65.536 tokens de contexto y hasta 32.768 tokens generados.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades multimodales: no validadas segun el autor; solo se documenta inferencia de texto.

## Casos de uso

- Despliegue en hardware Nebula de ListenAI: caso de uso principal y practicamente exclusivo. El modelo esta optimizado para el silicio Nebula y se ejecutaria mediante el llama.cpp adaptado y el runtime del fabricante, aprovechando la cuantizacion W4A16 para reducir huella de memoria.
- Generacion de codigo en entornos embebidos con Nebula: con un 86,89% de Pass@1 global en el test del autor, es adecuado para asistentes de codigo en Python, C++, Java y JavaScript desplegados sobre esta plataforma.
- Razonamiento sobre documentos largos: los 65.536 tokens de contexto empleados en la evaluacion lo hacen apto para tareas de comprension y respuesta sobre documentacion extensa, siempre que se ejecute en el stack Nebula.
- Evaluacion comparativa de cuantizacion: util como referencia para investigadores que quieran medir la perdida de calidad de un esquema INT4 E4M0 frente a FP16 en un modelo de 27B, usando los resultados publicados de codigo y MMLU-Pro.
- Prototipado de asistentes conversacionales en el ecosistema ListenAI: la interfaz llama-cli permite lanzar inferencias de texto rapidamente para validar flujos conversacionales antes de integrarlos en producto.
- Analisis en dominios cientificos y tecnicos: las precisiones superiores al 85% en biologia, quimica, matematicas y fisica lo hacen viable para tareas de apoyo en esos dominios sobre Nebula, con la cautela habitual sobre alucinaciones.

## Benchmarks y rendimiento

Resultados de codigo (Pass@1, 656 muestras):

| Modelo | Python | C++ | Java | JavaScript | Global |
|---|---:|---:|---:|---:|---:|
| FP16 baseline | 88,41% | 85,97% | 90,85% | 89,02% | 88,56% |
| W4A16_E4M0 | 86,58% | 82,92% | 92,07% | 85,97% | 86,89% |

Resultados de MMLU-Pro (accuracy, 12.032 muestras, contexto 65.536, 5-shot):

| Dominio | FP16 baseline | E4M0 |
|---|---:|---:|
| biology | 0,9163 | 0,9191 |
| business | 0,8910 | 0,8732 |
| chemistry | 0,8904 | 0,8931 |
| computer_science | 0,8756 | 0,8609 |
| economics | 0,8779 | 0,8791 |
| engineering | 0,7234 | 0,7038 |
| health | 0,7811 | 0,7713 |
| history | 0,7506 | 0,7532 |
| law | 0,6721 | 0,6811 |
| math | 0,9326 | 0,9393 |
| other | 0,7857 | 0,7922 |
| philosophy | 0,7755 | 0,7635 |
| physics | 0,8568 | 0,8591 |
| psychology | 0,8446 | 0,8496 |
| Global | 0,8306 | 0,8294 |

La cuantizacion E4M0 pierde 1,67 puntos en el global de codigo y solo 0,12 puntos en MMLU-Pro respecto al baseline FP16. En algunos dominios (matematicas, biologia, derecho, fisica) la version cuantizada incluso supera ligeramente al baseline, lo que sugiere ruido de evaluacion mas que una mejora real.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF pesa aproximadamente 19,7 GB (repo completo), por lo que la inferencia requiere del orden de 20 GB de memoria para los pesos, mas el espacio para el contexto KV y las activaciones FP16.
- GPU recomendadas: no aplica de forma estandar; la plataforma objetivo es el chip Nebula de ListenAI, cuyas especificaciones exactas no se detallan.
- Compatibilidad con GPU de consumo: no validada por el autor. El formato de cuantizacion propietario impide asumir que funcione en llama.cpp estandar sobre RTX 4090 u otras GPU de consumo.
- Otras plataformas: marcadas como "Not Validated" en la model card.
- Opciones de despliegue: exclusivamente el llama.cpp adaptado por ListenAI, con el runtime y driver de Nebula correspondientes. No se documenta compatibilidad con vLLM, TGI, Ollama ni llama.cpp upstream.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-27B-Nebula-GGUF | 27B | no disponible (evaluado a 65.536) | GGUF INT4 propietario | Apache-2.0 | Requiere stack ListenAI/Nebula |
| Qwen3.6-27B (base) | 27B | no disponible | safetensors FP16/BF16 | Apache-2.0 | Estandar, amplio ecosistema |
| Cuantizaciones GGUF estandar de Qwen3.6-27B | 27B | no disponible | GGUF Q4_K_M y similares | Apache-2.0 | llama.cpp, Ollama y otros motores estandar |

La diferencia clave frente al modelo base y frente a cuantizaciones GGUF convencionales no esta en calidad (la perdida medida es minima) sino en portabilidad: esta version solo es plenamente funcional sobre Nebula y con el framework adaptado por ListenAI.

## Limitaciones y advertencias

- Compatibilidad restringida: el formato de cuantizacion propietario puede no ser compatible con motores GGUF estandar; el autor lo advierte explicitamente.
- Plataforma unica: solo Nebula esta soportada; el resto de plataformas no se han validado.
- Multimodalidad no validada: solo se documenta inferencia de texto.
- Idiomas soportados no documentados: no hay informacion sobre cobertura linguistica en esta publicacion.
- Riesgo de alucinacion: inherente al modelo base; no se aportan datos especificos de calibracion o mitigacion.
- Sesgos: no se documentan evaluaciones de sesgo o seguridad en la model card.
- Licencia: Apache-2.0 heredada del modelo base, permisiva para uso comercial, pero conviene verificar los terminos del Qwen3.6-27B original y las condiciones de uso del runtime Nebula.
- Advertencia de produccion: al depender de un runtime y driver especificos del fabricante, el modelo queda atado a un stack cerrado y a la disponibilidad de soporte de ListenAI.
- Datos incompletos: arquitectura interna, contexto nativo, idiomas y capacidades de tool calling no estan documentados en esta publicacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Listen-AI/Qwen3.6-27B-Nebula-GGUF
- Modelo base Qwen3.6-27B: https://huggingface.co/Qwen/Qwen3.6-27B
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
