# hutoczky/GT-AQ

## Resumen

GT-AQ no es un modelo de IA, sino un lanzador portable y un parche de codigo fuente para llama.cpp orientado a la optimizacion de inferencia de modelos MoE en GPU mediante Vulkan. Su autor, el usuario de Hugging Face `hutoczky`, lo describe explicitamente como una herramienta que acelera la carga de los datos de expertos a la GPU en modelos MoE compatibles, y aclara que no contiene pesos de modelo ni es un conversor de modelos.

El paquete incluye un lanzador en Node.js (`gt-aq.cjs`) y una guia (`OLVASS_EL.md`), y requiere Node.js 20 o superior, Vulkan, una build de llama.cpp parcheada con la modificacion de GT-AQ y un GGUF MoE compatible con tensores de expertos en cuantizacion IQ4_XS. La unica configuracion probada que se documenta es Linux/Bazzite con una AMD Radeon RX 6700 XT, Vulkan y el modelo Qwen4-35B-A3B-Uncensored v3.4-i1 IQ4_XS, donde algunas ejecuciones comparativas mostraron una generacion de texto mas rapida.

Su relevancia es limitada y experimental: se publica con 0 descargas y 0 likes, sin licencia declarada en los metadatos, y el propio autor advierte de que el efecto depende del hardware, del modelo y de la configuracion de ejecucion, sin garantizar aceleracion general ni sostenida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: herramienta de optimizacion de inferencia para llama.cpp (no es un modelo) |
| Parametros totales | No disponible (no contiene pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (depende del GGUF MoE que se use) |
| Tipos de cuantizacion | Requiere tensores de expertos en IQ4_XS en el GGUF de destino |
| Idiomas soportados | No disponible (depende del modelo GGUF utilizado) |
| Licencia | No disponible en los metadatos; el codigo base de llama.cpp se distribuye bajo MIT (texto incluido en el repo) |
| Formato de pesos | No aplica (el modelo de destino debe ser GGUF) |

## Arquitectura y entrenamiento

GT-AQ no tiene arquitectura de red neuronal ni proceso de entrenamiento. Es un parche sobre un commit fijado de `ggml-org/llama.cpp` (commit `2ed8d0971bdc7b488dd58d21fd6ce1a0dc2b5737`) que modifica la ruta de carga de tensores de expertos en modelos MoE para aprovechar mejor la GPU a traves de Vulkan. El lanzador `gt-aq.cjs` orquesta la ejecucion con esa build parcheada.

El paquete se distribuye como `GT-AQ_Kori_Linux_Windows.zip` con SHA-256 `7b5562a90bbad005d099958c3f522713ab016342a075ca0cc9a036d9be5ae960`. No se documenta ningun dataset, tecnica de entrenamiento, RLHF/DPO ni innovacion de decodificacion mas alla del propio parche de carga de expertos. No hay informacion sobre el mecanismo interno exacto del parche.

## Capacidades

- Optimizacion de la carga de datos de expertos a GPU en modelos MoE bajo Vulkan.
- Lanzador portable para Linux y Windows (la ejecucion nativa en Windows con Vulkan no esta verificada).
- Integracion con llama.cpp mediante una build parcheada a partir de un commit concreto.
- Compatibilidad restringida: solo GGUF MoE con tensores de expertos IQ4_XS; no todos los GGUF, GPU ni configuraciones de ejecucion estan soportados.
- No ofrece generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues propias: todas dependen del modelo GGUF que se cargue.
- No incluye modo thinking, audio ni ninguna capacidad de modelo.

## Casos de uso

- Acelerar la inferencia local de modelos MoE en GPUs AMD con Vulkan: el parche busca mejorar el traslado de expertos a GPU, un cuello de botella habitual en MoE con cuantizacion agresiva como IQ4_XS.
- Experimentacion en equipos de gama media: la configuracion probada (RX 6700 XT, 12 GB de VRAM) sugiere su uso en hardware consumer para ejecutar MoE de ~35B totales con ~3B activos.
- Evaluacion comparativa de rendimiento en llama.cpp: permite medir diferencias de velocidad de generacion frente a una build upstream en el mismo modelo y ajustes.
- Entornos Linux tipo Bazzite/SteamOS: el lanzador y la guia estan pensados para distribuciones orientadas a gaming con soporte Vulkan.
- Pruebas de reproducibilidad en investigacion: al fijar un commit de llama.cpp y un SHA-256 del ZIP, se puede auditar la build utilizada en experimentos de inferencia.
- Prototipado de pipelines de inferencia MoE en local: util como punto de partida antes de migrar a soluciones mas estables como vLLM o llama.cpp upstream.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica que, en algunas ejecuciones comparativas sobre Linux/Bazzite, AMD Radeon RX 6700 XT, Vulkan y Qwen4-35B-A3B-Uncensored v3.4-i1 IQ4_XS, la generacion de texto fue mas rapida, sin cifras concretas ni garantia de aceleracion general o sostenida.

## Requisitos de hardware

- VRAM: no disponible de forma especifica; depende del GGUF MoE cargado. El modelo de referencia (35B-A3B en IQ4_XS) requiere aproximadamente 18-20 GB en cuantizacion de 4 bits, aunque no se documenta el reparto entre GPU y CPU.
- GPU probada: AMD Radeon RX 6700 XT (12 GB) con Vulkan en Linux/Bazzite.
- GPU recomendadas: no disponibles; el autor no publica una lista. Al estar basado en Vulkan, en teoria podria funcionar en GPUs AMD, Intel y NVIDIA con soporte Vulkan, pero solo se ha verificado la configuracion AMD citada.
- Compatibilidad con GPU consumer: si, al menos la RX 6700 XT documentada; no hay datos de otras.
- Despliegue: requiere una build de llama.cpp parcheada con GT-AQ, Node.js 20 o superior y Vulkan. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se afirma cualitativamente que algunas ejecuciones fueron mas rapidas.

## Comparativa con modelos similares

No disponible. GT-AQ no es un modelo, por lo que no hay comparativa directa con modelos de IA. Como referencia de herramientas equivalentes en la misma categoria (optimizacion de inferencia MoE en llama.cpp):

| Herramienta | Tipo | Requisitos | Licencia | Disponibilidad |
|---|---|---|---|---|
| GT-AQ | Parche + lanzador para llama.cpp (Vulkan, MoE IQ4_XS) | Node.js 20+, Vulkan, build parcheada, GGUF MoE IQ4_XS | No disponible (base llama.cpp MIT) | Hugging Face, 0 descargas |
| llama.cpp upstream | Motor de inferencia GGUF | Compilacion estandar | MIT | GitHub, ampliamente usado |
| vLLM | Servidor de inferencia GPU | CUDA, Python | Apache 2.0 | GitHub, produccion |
| Ollama | Empaquetado de llama.cpp | Instalador | MIT | Ampliamente usado |

## Limitaciones y advertencias

- No es un modelo: no genera texto ni tiene capacidades propias; todo depende del GGUF que se cargue.
- Compatibilidad muy restringida: solo GGUF MoE con tensores de expertos IQ4_XS; no todos los modelos, GPUs ni configuraciones funcionan.
- Aceleracion no garantizada: el autor advierte de que el efecto depende del hardware, modelo y ajustes, y no promete mejora general ni sostenida.
- Windows: el arranque esta documentado, pero no se ha verificado la ejecucion nativa con Vulkan en Windows.
- Licencia no declarada en los metadatos de Hugging Face; el codigo base de llama.cpp es MIT, pero la licencia del parche y del lanzador no se especifica, lo que supone un riesgo para uso comercial.
- Proyecto sin traccion: 0 descargas y 0 likes, sin pipeline ni idiomas declarados; no hay evidencia de mantenimiento.
- Depende de un commit fijado de llama.cpp, por lo que puede quedar desactualizado frente a upstream.
- Riesgo de alucinacion y sesgos: no aplica a la herramienta en si, sino al modelo GGUF que se utilice con ella.

## Enlaces

- Hugging Face: https://huggingface.co/hutoczky/GT-AQ
- Paquete ZIP: https://huggingface.co/hutoczky/GT-AQ/resolve/main/GT-AQ_Kori_Linux_Windows.zip?download=true
- Licencia de llama.cpp (MIT): https://huggingface.co/hutoczky/GT-AQ/blob/main/LICENSE-llama.cpp.txt
- Commit base de llama.cpp: https://github.com/ggml-org/llama.cpp/tree/2ed8d0971bdc7b488dd58d21fd6ce1a0dc2b5737
