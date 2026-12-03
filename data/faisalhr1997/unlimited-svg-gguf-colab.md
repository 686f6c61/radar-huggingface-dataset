# faisalhr1997/Unlimited-SVG-GGUF-Colab

## Resumen

Unlimited-SVG-GGUF-Colab es un paquete listo para ejecutar del modelo baidu/Unlimited-SVG, un modelo multimodal de vision-lenguaje especializado en convertir imagenes en codigo SVG vectorial. Este repositorio, publicado por el usuario faisalhr1997, no contiene el modelo original en safetensors sino una cuantizacion GGUF en formato Q4_K_M (1,95 GB) junto con el proyector de vision en BF16 (867 MB) y un binario CUDA precompilado de `llama-mtmd-cli` construido a partir de un fork parcheado de llama.cpp. El objetivo es eliminar la friccion de compilacion y permitir ejecutar el modelo en Google Colab, tanto con GPU T4 como en modo solo CPU.

El modelo base cuenta con aproximadamente 2.930 millones de parametros (2,93 B) y una ventana de contexto maxima de 32.768 tokens, con hasta 30.000 tokens de salida, lo que resulta adecuado para generar documentos SVG extensos. La licencia es Apache 2.0, lo que facilita su uso comercial. La relevancia actual radica en la conversion automatica de imagenes raster (logos, diagramas, planos, graficos) a vectores editables, una tarea tradicionalmente manual o resuelta con herramientas de trazado que pierden estructura semantica.

El repositorio acumula 879 descargas y un tamano total de 2,9 GB, e incluye un script `prep.py` para preprocesar las imagenes de entrada (redimensionado a 2048x2048 sobre fondo gris, aplanado del canal alfa sobre blanco). La plantilla de chat utilizada es `deepseek-ocr`, un detalle relevante para la integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje (VLM) basada en transformer, con proyector de vision; pesos en formato GGUF para llama.cpp |
| Parametros totales | 2.934.734.080 (aprox. 2,93 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens totales; hasta 30.000 tokens de salida |
| Tipos de cuantizacion | Q4_K_M (1,95 GB); proyector de vision en BF16 (867 MB) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (modelo y proyector de vision); binario CUDA precompilado en `.tar.gz` |

## Arquitectura y entrenamiento

El modelo base es baidu/Unlimited-SVG, un modelo multimodal compuesto por un codificador de vision y un modelo de lenguaje, unidos mediante un proyector de vision (mmproj). El repositorio distribuido aqui no incluye detalles del entrenamiento original; la model card solo describe el empaquetado GGUF, el proyector BF16 y el binario de inferencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion practica de este repositorio es la integracion con llama.cpp mediante un parche especifico (`llama.cpp-unlimited-svg.patch`) sobre el commit `ce94c097b`, que habilita la inferencia multimodal con `llama-mtmd-cli`. La plantilla de chat empleada es `deepseek-ocr`, y se recomienda desactivar Flash Attention (`--flash-attn off`) y usar temperatura 0 para tareas deterministas como logos o diagramas. El preprocesado de imagen es obligatorio: redimensionado a 2048x2048 con relleno gris y aplanado del alfa sobre blanco.

## Capacidades

- Generacion de codigo SVG a partir de imagenes raster (image-to-SVG).
- Conversion de logos, diagramas, graficos y planos CAD a vectores editables.
- Procesamiento de imagenes con transparencia (canal alfa aplanado sobre blanco).
- Generacion de documentos SVG extensos, con hasta 30.000 tokens de salida.
- Inferencia multimodal con proyector de vision dedicado.
- Ejecucion en GPU (offload completo con `-ngl 99`) o en CPU (`-ngl 0`).
- Compatibilidad con llama.cpp y el binario `llama-mtmd-cli`.
- Capacidad conversacional segun los tags del repositorio (no detallada).
- No se documentan capacidades de tool calling, agentes, audio ni modo thinking.

## Casos de uso

- Vectorizacion de logos corporativos: se introduce el PNG del logo y el modelo genera un SVG editable con formas y trazados, util para manuales de marca y produccion grafica.
- Conversion de diagramas tecnicos: a partir de capturas de diagramas de flujo o esquemas, se obtiene SVG escalable para documentacion tecnica.
- Digitalizacion de planos y dibujos CAD: el modelo puede reconstruir geometrias vectoriales de planos rasterizados, adecuado por su ventana de 32.768 tokens para dibujos complejos.
- Generacion de graficos vectoriales para publicaciones: convertir graficos estadisticos en imagen a SVG para informes y articulos con calidad de impresion.
- Prototipado en Colab sin infraestructura propia: el paquete precompilado permite probar el modelo en una T4 gratuita sin compilar llama.cpp, ideal para evaluaciones rapidas.
- Automatizacion de pipelines de diseno: integracion del binario en scripts que procesen lotes de imagenes y produzcan SVG, con temperatura 0 para resultados reproducibles.
- Conversion de ilustraciones y fotos naturales: con temperaturas de 0,5 a 0,8 se pueden generar aproximaciones vectoriales de imagenes fotograficas para estilizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo Q4_K_M ocupa 1,95 GB y el proyector BF16 867 MB, por lo que se requieren aproximadamente 3 GB solo para los pesos, mas memoria para el contexto de hasta 32.768 tokens.
- GPU recomendadas: Google Colab T4 (16 GB) es el objetivo declarado; tambien cabria en RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM, dado el tamano reducido de los pesos.
- Opciones de despliegue: llama.cpp mediante el binario `llama-mtmd-cli` precompilado incluido; tambien es posible compilar llama.cpp con el parche proporcionado. No se documenta soporte para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unlimited-SVG (este repo, GGUF Q4_K_M) | 2,93 B | 32.768 | Image-to-SVG | Apache 2.0 | GGUF + binario Colab |
| baidu/Unlimited-SVG (original) | 2,93 B | No disponible | Image-to-SVG | Apache 2.0 | Pesos originales en HF |
| Alternativas especializadas en image-to-SVG | No disponible | No disponible | Image-to-SVG | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base; deben evaluarse antes de uso en produccion.
- Riesgo de alucinacion en la generacion de SVG: el modelo puede inventar formas o elementos no presentes en la imagen de entrada.
- El preprocesado es obligatorio: imagenes no redimensionadas a 2048x2048 con relleno gris y alfa aplanado pueden degradar el resultado.
- El contexto esta limitado a 32.768 tokens; imagenes muy complejas pueden agotar la ventana.
- No se especifican los idiomas soportados, lo que limita su uso en tareas multilingues.
- El binario precompilado esta vinculado a un commit concreto de llama.cpp (`ce94c097b`) y a un parche especifico; puede quedar desactualizado o fallar en otros entornos.
- Se recomienda desactivar Flash Attention; su activacion no esta validada.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base baidu/Unlimited-SVG.
- No hay informacion sobre tool calling, agentes ni modo thinking, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/faisalhr1997/Unlimited-SVG-GGUF-Colab
- Modelo base: https://huggingface.co/baidu/Unlimited-SVG
- llama.cpp (repositorio oficial): https://github.com/ggml-org/llama.cpp
