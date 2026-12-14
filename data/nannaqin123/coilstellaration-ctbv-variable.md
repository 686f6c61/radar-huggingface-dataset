# NannaQin123/coilstellaration-ctbv-variable

## Resumen

CoilStellaration CTBV Variable es un modelo ONNX optimizado para CPU que resuelve el problema inverso de diseño de bobinas en reactores de fusión de tipo stellarator, dentro del benchmark CoilStellaration organizado por Proxima Fusion. Dado un contorno de plasma representado en serie de Fourier, junto con cuatro requisitos de ingeniería, el número de periodos de campo y el número de bobinas independientes, el modelo devuelve los coeficientes de Fourier de las bobinas y sus corrientes asociadas. Está desarrollado por NannaQin123 como una variante del modelo Net LM de a-hernandez.

El modelo no es un LLM ni un transformer generativo: es un predictor neuronal acoplado a un optimizador de Levenberg-Marquardt (LM) que combina la predicción de la red con la resolución numérica del sistema físico. Las modificaciones de CTBV se centran en reducir cálculos físicos redundantes y mejorar la eficiencia de inferencia en CPU, reutilizando cálculos de geometría de Fourier, simplificando la evaluación del campo magnético y omitiendo bloques geométricos de las ecuaciones normales cuando su contribución es nula.

El artefacto principal es un fichero `model.onnx` autocontenido de 47,79 MiB (el repositorio completo ocupa 0,1 GB). Su relevancia radica en que permite ejecutar el pipeline de diseño de bobinas en hardware sin GPU, algo poco habitual en herramientas de física computacional de este tipo. Soporta tanto la pista Variable Shape como la Fixed Shape del benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Predictor neuronal acoplado a optimizador Levenberg-Marquardt (derivado de Net LM) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX; el autor indica "quantized" en los tags respecto al modelo base) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, 47,79 MiB) |

## Arquitectura y entrenamiento

CTBV Variable parte de Net LM, que combina una predicción neuronal con un solver de Levenberg-Marquardt para resolver el sistema no lineal de ecuaciones que relaciona la geometría del plasma con la configuración de bobinas. Las modificaciones de CTBV son de eficiencia computacional: reutilización de los cálculos de geometría en serie de Fourier, evaluación simplificada del campo magnético y omisión de bloques geométricos de las ecuaciones normales cuando sus contribuciones son cero. Se preservan las comprobaciones físicas originales y las rutas de fallback del modelo base.

No se dispone de información sobre el número de tokens o muestras de entrenamiento, la composición del dataset más allá de la referencia a `proxima-fusion/coilstellaration`, ni sobre si hubo ajuste fino con RLHF/DPO (categorías no aplicables a este tipo de modelo). El modelo base es `a-hernandez/coilstellaration-net-lm`, del que hereda pesos y solver; CTBV añade las optimizaciones descritas y una versión cuantizada del predictor.

## Capacidades

- Resolución del problema inverso de bobinas: dado un contorno de plasma en Fourier, cuatro requisitos de ingeniería, número de periodos de campo y número de bobinas independientes, devuelve coeficientes de Fourier de bobinas y corrientes.
- Soporte de la pista Variable Shape del benchmark CoilStellaration.
- Soporte de la pista Fixed Shape del mismo benchmark.
- Inferencia en CPU sin GPU, gracias a la optimización de cálculos físicos redundantes.
- Ejecución vía ONNX Runtime.
- Conserva las comprobaciones físicas y rutas de fallback del modelo base Net LM.
- No soporta tool calling, agentes, razonamiento multi-step genérico ni capacidades multilingües: es un modelo de dominio científico específico.

## Casos de uso

- Diseño exploratorio de bobinas en stellarators: el modelo permite generar configuraciones iniciales de bobinas y corrientes a partir de un contorno de plasma y restricciones de ingeniería, acelerando la fase de exploración previa a la simulación de alta fidelidad.
- Ejecución en entornos sin GPU: al ser un ONNX de 47,79 MiB optimizado para CPU, puede desplegarse en estaciones de trabajo modestas, portátiles o servidores sin acelerador, lo que facilita la reproducibilidad del benchmark.
- Integración en pipelines de CI/CD de investigación: el tamaño reducido y el formato ONNX permiten versionar y ejecutar el modelo en integración continua para validar cambios en geometrías de plasma o requisitos de ingeniería.
- Evaluación comparativa en el benchmark CoilStellaration: sirve como referencia para medir el impacto de optimizaciones de eficiencia frente al modelo base Net LM en las pistas Variable y Fixed Shape.
- Prototipado de herramientas de física computacional: el código y los pesos en ONNX pueden incrustarse en aplicaciones de escritorio o notebooks para docencia e investigación en fusión.
- Barrido de parámetros de ingeniería: permite evaluar rápidamente cómo cambian las bobinas resultantes al modificar los cuatro requisitos de ingeniería, los periodos de campo o el número de bobinas, sin recompilar ni recurrir a GPU.
- Verificación de configuraciones candidatas: las comprobaciones físicas y rutas de fallback heredadas permiten descartar soluciones inviables antes de pasar a simulaciones magnetohidrodinámicas más costosas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas numéricas del benchmark CoilStellaration (ni de las pistas Variable ni Fixed Shape) ni comparaciones cuantitativas con Net LM.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para inferencia en CPU.
- GPU recomendadas: no necesarias. Puede ejecutarse en CPU; no se documenta soporte GPU específico más allá de la compatibilidad estándar de ONNX Runtime.
- Cabe en cualquier equipo consumer: el artefacto `model.onnx` ocupa 47,79 MiB, por lo que la huella de memoria es mínima comparada con modelos generativos.
- Opciones de despliegue: ONNX Runtime (CPU o GPU según el proveedor de ejecución configurado). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoilStellaration CTBV Variable | Predictor neuronal + LM (ONNX) | 47,79 MiB (ONNX) | no aplica | MIT | Hugging Face |
| a-hernandez/coilstellaration-net-lm | Predictor neuronal + LM (modelo base) | no disponible | no aplica | MIT (según model card fijada) | Hugging Face |
| Otros participantes del benchmark CoilStellaration | no disponible | no disponible | no aplica | no disponible | no disponible |

La comparativa principal es con Net LM, del que CTBV Variable deriva. Las diferencias documentadas son de eficiencia en CPU (reutilización de geometría de Fourier, evaluación simplificada del campo magnético, omisión de bloques nulos en las ecuaciones normales) y la distribución en formato ONNX cuantizado. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- Modelo de dominio específico: no es un LLM; no genera texto, no razona en lenguaje natural ni soporta tool calling o agentes.
- Sin métricas publicadas: la model card no incluye resultados del benchmark, por lo que no es posible evaluar su precisión relativa frente a Net LM u otras variantes sin ejecutarlo.
- Dependencia del modelo base: hereda pesos, solver y comprobaciones físicas de `a-hernandez/coilstellaration-net-lm`; cualquier limitación del modelo base se traslada.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero el predictor neuronal puede producir soluciones físicamente inviables; las rutas de fallback y comprobaciones físicas mitigan parcialmente este riesgo, aunque no se documenta su cobertura.
- Idiomas: no aplica; el modelo no procesa lenguaje natural.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; se debe conservar el aviso de copyright de NannaQin123 (modificaciones CTBV) y respetar la declaración MIT del modelo base de a-hernandez.
- Sin garantías: la licencia MIT excluye garantías; para uso en producción en entornos de ingeniería real se recomienda validación con simulaciones de alta fidelidad.
- Fecha de creación futura en los metadatos (2026-12-14): conviene verificar la vigencia y el estado del repositorio antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NannaQin123/coilstellaration-ctbv-variable
- Modelo base Net LM: https://huggingface.co/a-hernandez/coilstellaration-net-lm
- Revisión fijada del modelo base: https://huggingface.co/a-hernandez/coilstellaration-net-lm/tree/7699d8b0e61f61c36dee41ec29468505caa1382c
- Model card del modelo base (declaración MIT): https://huggingface.co/a-hernandez/coilstellaration-net-lm/blob/7699d8b0e61f61c36dee41ec29468505caa1382c/README.md
- Benchmark CoilStellaration (Space de Proxima Fusion): https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Dataset CoilStellaration: https://huggingface.co/datasets/proxima-fusion/coilstellaration
