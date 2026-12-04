# fiore-lab/ExpertAtlas-Kimi-K3.1-Pro

## Resumen

ExpertAtlas-Kimi-K3.1-Pro es un paquete de motor de inferencia, no un modelo de pesos, desarrollado por Fiore-lab para ejecutar Kimi K3.1-Pro de Moonshot AI en un clúster de NVIDIA DGX Spark. El modelo original ocupa 1,56 TB en su formato de publicación, lo que lo sitúa fuera del alcance de cualquier GPU individual; este proyecto resuelve ese problema distribuyendo la inferencia entre varios nodos DGX Spark mediante una arquitectura de paralelismo tensorial (TP) combinada con nodos "Pendant" que alojan expertos del modelo.

El paquete permite dos configuraciones: 16 nodos (8 TP + 8 Pendant) con los expertos en MXFP4 tal como se publicaron, o 12 nodos (8 TP + 4 Pendant) con los expertos cuantizados a EXL3 de 3 bits. Solo los 8 nodos TP necesitan conectarse a un switch de 200G; cada nodo Pendant se cablea directamente a un nodo TP, lo que reduce el coste de red a un switch de 8 puertos.

Es relevante porque demuestra una vía práctica para servir un modelo de escala frontera (contexto de 1M tokens, arquitectura MoE) sobre hardware de consumo profesional como DGX Spark, con decodificación especulativa mediante el modelo borrador DSpark. El repositorio de Hugging Face no contiene archivos: todo el código, scripts e instrucciones están en GitHub bajo licencia Apache-2.0, mientras que los pesos del modelo quedan sujetos a la licencia de Kimi K3.1-Pro de Moonshot AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del modelo base Kimi K3.1-Pro; motor de inferencia distribuido propio de Fiore-lab |
| Parametros totales | no disponible (el modelo base ocupa 1,56 TB en su formato de publicacion) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens (configuracion medida con contexto 1M) |
| Tipos de cuantizacion | MXFP4 (expertos, formato original); EXL3 3-bit (expertos); EXL3 5-bit (no expertos) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para los archivos de Fiore-lab; pesos bajo Kimi K3.1-Pro License (Moonshot AI) |
| Formato de pesos | no disponible (el paquete no contiene pesos; se descargan de repositorios externos) |

## Arquitectura y entrenamiento

El paquete no entrena ningun modelo: es un motor de inferencia que orquesta la ejecucion del modelo Kimi K3.1-Pro de Moonshot AI, de arquitectura MoE, sobre un cluster de DGX Spark. La topologia de despliegue combina 8 nodos con paralelismo tensorial (TP) conectados a un switch de 200G, mas nodos Pendant que alojan los expertos y se cablean directamente a cada nodo TP. En la configuracion de 16 nodos los expertos se mantienen en MXFP4 (formato original de publicacion); en la de 12 nodos se cuantizan a EXL3 de 3 bits. Los pesos no-expertos pueden servirse en EXL3 de 5 bits.

El motor incluye un daemon Pendant, una API compatible con OpenAI, un panel de control, un lanzador y una herramienta de gestion de pesos, todo codigo propio de Fiore-lab. Para acelerar la decodificacion incorpora decodificacion especulativa mediante el modelo borrador DSpark de Inferact (desarrollado con el equipo speculators de Red Hat AI), que segun las mediciones multiplica por 1,5-2 la velocidad de decodificacion segun el contenido. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento mediante el modelo base Kimi K3.1-Pro (capacidades detalladas del modelo no disponibles en la informacion proporcionada).
- Ventana de contexto de hasta 1M tokens, segun la configuracion medida por el autor.
- Decodificacion especulativa con el modelo borrador DSpark para acelerar la generacion.
- API compatible con OpenAI, lo que facilita la integracion con clientes y frameworks existentes.
- Panel de control para gestion y monitorizacion del despliegue.
- Despliegue distribuido multi-nodo con dos perfiles de hardware (12 o 16 nodos DGX Spark).
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Procesamiento de documentos extensos: con una ventana de 1M tokens, el modelo puede ingerir libros completos, expedientes o bases de codigo en una sola peticion, adecuado para analisis legal, auditoria documental o revision de contratos largos.
- Investigacion sobre inferencia distribuida: el paquete sirve como referencia reproducible para estudiar paralelismo tensorial, cuantizacion de expertos y decodificacion especulativa sobre hardware DGX Spark.
- Despliegue de modelos frontera en entornos con hardware modesto: permite servir un modelo de 1,56 TB sin acceso a GPUs de centro de datos, agregando capacidad mediante nodos DGX Spark y un unico switch de 8 puertos.
- Laboratorios de evaluacion de modelos: la API compatible con OpenAI permite conectar el despliegue a harnesses de evaluacion existentes sin adaptadores adicionales.
- Pruebas de cuantizacion extrema: la comparativa entre expertos en MXFP4 y EXL3 3-bit permite medir el impacto de la cuantizacion en calidad y velocidad sobre el mismo modelo base.
- Prototipado de asistentes con contexto largo: integracion en aplicaciones de chat o analisis que requieran mantener conversaciones o estados de decenas o cientos de miles de tokens.
- Formacion y demostraciones: el panel de control y el lanzador facilitan montar demostraciones de inferencia multi-nodo en entornos academicos o de formacion tecnica.

## Benchmarks y rendimiento

Mediciones del autor sobre su flota: prompt de 128K, una peticion, no-expertos en EXL3 5-bit, contexto 1M.

| Metrica | 12 nodos (expertos EXL3 3-bit) | 16 nodos (expertos MXFP4) |
|---|---:|---:|
| Prefill | 954 tok/s | 983 tok/s |
| Decodificacion sin DSpark | 16,5 tok/s (60,6 ms/token) | 15,8 tok/s (63,3 ms/token) |
| Decodificacion con DSpark | aprox. 1,5-2x segun contenido | aprox. 1,5-2x segun contenido |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: NVIDIA DGX Spark (GB10). El paquete solo funciona en esta plataforma, segun el autor.
- Configuracion minima: 12 nodos DGX Spark (8 TP + 4 Pendant) con expertos en EXL3 3-bit.
- Configuracion completa: 16 nodos DGX Spark (8 TP + 8 Pendant) con expertos en MXFP4.
- Red: un switch de 200G de 8 puertos para los nodos TP; los Pendant se conectan directamente a un nodo TP.
- Almacenamiento: el modelo base ocupa 1,56 TB en su formato de publicacion, mas los pesos auxiliares (no-expertos EXL3 5-bit, expertos EXL3 3-bit y modelo borrador DSpark).
- Opciones de despliegue: motor propio de Fiore-lab con API compatible con OpenAI; no se menciona soporte para vLLM, llama.cpp, Ollama o TGI.
- VRAM por nodo, GPU consumer compatibles, latencia y throughput fuera de las cifras medidas: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ExpertAtlas-Kimi-K3.1-Pro (este paquete) | no disponible (modelo base de 1,56 TB) | 1M tokens | Apache-2.0 (codigo) + Kimi K3.1-Pro License (pesos) | GitHub, requiere 12-16 nodos DGX Spark |
| Kimi K3.1-Pro (Moonshot AI, modelo base) | no disponible (1,56 TB) | 1M tokens | Kimi K3.1-Pro License | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros paquetes de inferencia distribuida comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total de hardware: solo funciona en NVIDIA DGX Spark; no es desplegable en GPUs convencionales ni en la nube generica.
- El repositorio de Hugging Face no contiene archivos; el paquete, los scripts y la documentacion estan en GitHub y los pesos deben descargarse por separado.
- Los pesos del modelo y cualquier derivado estan sujetos a la Kimi K3.1-Pro License de Moonshot AI, no a Apache-2.0; es necesario revisar sus terminos para uso comercial.
- El rendimiento medido es del autor sobre su propia flota; no hay verificacion independiente.
- La decodificacion sin DSpark es lenta (15,8-16,5 tok/s) para un modelo de esta escala; la aceleracion con DSpark depende del contenido.
- Con cuantizacion EXL3 3-bit en los expertos puede haber perdida de calidad respecto a MXFP4; no se han publicado evaluaciones de calidad.
- Proyecto independiente no afiliado a Moonshot AI, NVIDIA, Inferact ni Red Hat; sin descargas ni likes en Hugging Face en el momento de la consulta.
- Sesgos, riesgo de alucinacion e idiomas soportados del modelo base: no disponible en la informacion proporcionada.
- Requiere gestion de un cluster multi-nodo (12-16 maquinas), con la complejidad operativa que ello implica en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/fiore-lab/ExpertAtlas-Kimi-K3.1-Pro
- Repositorio GitHub: https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro
- Ultima release: https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro/releases/latest
- Issues: https://github.com/fiore-labo/ExpertAtlas-Kimi-K3.1-Pro/issues
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Modelo borrador DSpark: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- No-expertos EXL3 5-bit: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-non-expert-EXL3-5bit
- Expertos EXL3 3-bit: https://huggingface.co/fiore-lab/Kimi-K3.1-Pro-experts-EXL3-3bit
