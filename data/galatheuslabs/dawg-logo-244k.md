# galatheuslabs/dawg-logo-244k

## Resumen

Tiny DAWG for Logo es un modelo de clasificación de texto muy pequeno (243.852 parámetros) desarrollado por Galatheus Labs. Su función es interpretar peticiones cortas en inglés para dibujar y traducirlas en instrucciones que un motor de dibujo en navegador ejecuta localmente: selecciona un procedimiento de una biblioteca fija de 1.136 dibujos, junto con color, cantidad y tamaño.

El modelo es relevante por su enfoque de despliegue extremo: se ejecuta íntegramente en el navegador mediante un worker de JavaScript sobre CPU, sin WebGPU ni servicio remoto de inferencia. Con pesos FP16 de 487.704 bytes (aproximadamente 0,46 MB), demuestra que un transformer causal de dos capas puede resolver una tarea de control estructurado con recursos mínimos.

No es un modelo de propósito general: no mantiene conversación, no genera texto libre ni inventa nuevos contornos. Su dominio se limita a descripciones breves de sujetos pertenecientes a su biblioteca de procedimientos Logo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal de 2 capas con 4 cabezas de atención (ancho de cabeza 16, ancho oculto 64) |
| Parametros totales | 243.852 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (acepta hasta 15 palabras conocidas por sujeto) |
| Tipos de cuantizacion | FP16 (pesos en `tiny.f16`) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | FP16 little-endian (`tiny.f16`) + metadatos JSON (`tiny.json`, `labels.json`) |

## Arquitectura y entrenamiento

El modelo es un transformer causal de dos capas con ancho oculto de 64 y cuatro cabezas de atención de 16 valores cada una. El generador DAWG emplea códigos de ocho valores, ocho bancos de decodificadores, 64 pesos por tile y correcciones de capa de rango cuatro. Cuatro pools de atención y clasificadores leen los estados ocultos para producir las salidas (procedimiento, color, cantidad y tamaño).

Se entrenó desde cero sobre 19.383 peticiones sintéticas con etiquetas de procedimiento conocidas, y todos los nombres de procedimiento aparecieron durante el entrenamiento. No se menciona el uso de RLHF, DPO ni datos adicionales. El vocabulario omite palabras desconocidas y admite hasta 15 palabras conocidas por sujeto. La inferencia en navegador genera ambos bloques de pesos en CPU al cargar el modelo y los reutiliza en peticiones posteriores.

## Capacidades

- Clasificación de texto para seleccionar un procedimiento de dibujo entre 1.136 opciones de una biblioteca fija.
- Extracción de atributos de la petición: procedimiento, color, cantidad y tamaño.
- Procesamiento de descripciones cortas en inglés (hasta 15 palabras conocidas por sujeto).
- Ejecución local en navegador sobre CPU mediante JavaScript, sin WebGPU ni servicio remoto.
- Separación de sujetos y disposición en el lienzo delegada al navegador.
- Modo biblioteca para seleccionar manualmente el procedimiento.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni chat general.

## Casos de uso

- Aplicaciones de dibujo interactivo en navegador: el modelo traduce peticiones como "draw three orange rockets" en llamadas a procedimientos Logo, permitiendo interfaces de creación gráfica sin backend.
- Herramientas educativas de programación: sirve para enseñar conceptos de procedimientos y parámetros mostrando cómo una descripción en lenguaje natural se convierte en instrucciones ejecutables.
- Demos de IA en el navegador: su huella de 0,46 MB permite integrarlo en páginas estáticas sin infraestructura de servidor ni costes de inferencia.
- Generación de bocetos rápidos en aplicaciones de productividad: un campo de texto puede invocar dibujos predefinidos para ilustrar notas o documentos.
- Prototipado de interfaces de voz o texto a gráfico: como componente de un pipeline mayor que convierte comandos en elementos visuales.
- Pruebas de concepto de modelos embebidos: referencia para investigar transformers mínimos ejecutados en entornos restringidos (navegador, dispositivos sin GPU).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU del navegador con pesos FP16 de 487.704 bytes.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU capaz de ejecutar JavaScript.
- Cabe en consumer GPU: sí, aunque no es necesario; también cabe en dispositivos sin GPU.
- Opciones de despliegue: runtime JavaScript en navegador (worker de CPU); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la generación de pesos ocurre una vez al cargar el modelo y se reutiliza.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Por su naturaleza (clasificador de texto de dominio cerrado ejecutado en navegador), no hay alternativas documentadas en la ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tiny DAWG for Logo | 243.852 | no disponible | no disponible | Hugging Face + runtime JS |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio cerrado: solo reconoce sujetos de una biblioteca fija de 1.136 dibujos; no puede inventar contornos nuevos.
- No es un modelo conversacional: no responde preguntas generales ni mantiene diálogo.
- Riesgo de clasificación errónea: puede elegir el sujeto equivocado con pistas indirectas, palabras poco familiares o formulaciones inusuales.
- Idioma limitado al inglés y a peticiones cortas (hasta 15 palabras conocidas por sujeto).
- Licencia no disponible: debe verificarse antes de cualquier uso comercial o redistribución.
- Sin datos de benchmarks: no hay evidencia pública de precisión cuantitativa.
- Depende de la biblioteca de procedimientos Logo y de la correspondencia con Pinhead y Openclipart para el renderizado.

## Enlaces

- Hugging Face: https://huggingface.co/galatheuslabs/dawg-logo-244k
- Demo Sketchbook: https://galatheus-labs.github.io/dawg/paper/demo/?model=tiny
- Runtime en navegador: https://github.com/galatheus-labs/dawg/blob/main/paper/demo/logo/tiny.js
- Procedimientos Logo: https://github.com/galatheus-labs/dawg/tree/main/paper/demo/logo
- Pinhead: https://github.com/waysidemapping/pinhead
- Openclipart: https://openclipart.org/share
