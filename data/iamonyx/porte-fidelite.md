# iamonyx/porte-fidelite

## Resumen

`porte-fidelite` es un repositorio de herramientas de control de calidad publicado por el usuario `iamonyx`, no un modelo de lenguaje en sentido estricto. Contiene dos utilidades orientadas a verificar la coherencia visual y auditiva de un personaje virtual llamado Onyx: una "puerta" de control de imagenes (`qa-gate/`) y un verificador de voz (`verificateur-voix/`). El objetivo es filtrar automaticamente imagenes y grabaciones que no coincidan con la referencia canonica del personaje antes de que lleguen a revision humana o publicacion.

Tecnicamente, la puerta de imagenes combina tres comprobaciones: comparacion de paleta en espacio Lab con distancia CIEDE2000, una heuristica de proporciones cabeza/siluatura y un pre-filtro de similitud coseno con DINOv2-small en ONNX ejecutado en CPU. El verificador de voz mide la frecuencia fundamental mediana de un audio y comprueba que caiga dentro de la banda de referencia (123-151 Hz). Todo funciona en local y sin servicios externos.

Su relevancia es acotada: se trata de una herramienta de nicho para un flujo de produccion concreto (generacion de imagenes y voz de un personaje con apariencia y timbre bloqueados), no de un modelo fundacional reutilizable por la comunidad. La licencia MIT cubre el codigo, pero la referencia canonica del personaje no se distribuye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal propio; pipeline de scripts Python con un modelo auxiliar DINOv2-small (ONNX, CPU) para similitud visual |
| Parametros totales | No disponible (DINOv2-small es un modelo de terceros usado como pre-filtro) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible (DINOv2-small se distribuye en ONNX para CPU) |
| Idiomas soportados | Frances (documentacion y mensajes de la herramienta) |
| Licencia | MIT (codigo); la referencia canonica del personaje queda fuera del repositorio |
| Formato de pesos | No aplica al repositorio; DINOv2-small se obtiene como ONNX desde `onnx-community/dinov2-small` |

## Arquitectura y entrenamiento

No hay un modelo entrenado por el autor. El repositorio orquesta tres comprobaciones deterministas o heuristicas sobre imagenes y una sobre audio. La comprobacion de paleta compara colores dominantes frente a la carta grafica en espacio Lab (iluminante D65) usando ΔE CIEDE2000, con umbral de PASS si el ΔE mediano es ≤ 6,5 y la cobertura conforme es ≥ 85 %. La comprobacion de proporciones estima la relacion anchura de cabeza / altura de silueta y la contrasta con valores canonicos (busto ≈ 0,70; cuerpo entero ≈ 0,47). La similitud visual usa coseno sobre embeddings de DINOv2-small en ONNX, ejecutado en CPU, y actua solo como pre-filtro.

La puerta de voz calcula la frecuencia fundamental mediana de un WAV y la valida contra una banda de 123-151 Hz (referencia 137 Hz). El diseno es deliberadamente local y sin dependencias de servicios externos una vez instaladas las dependencias. El autor documenta calibracion de umbrales y pruebas negativas (por ejemplo, un desplazamiento de tono de +18° reduce la cobertura al 7 % y produce REJET).

## Capacidades

- Clasificacion automatica de imagenes en tres veredictos: PASS, A SURVEILLER y REJET, con resumen de texto y reporte JSON.
- Codigos de salida para integracion en scripts: `0` si todo es PASS, `1` si hay al menos un A SURVEILLER, `2` si hay al menos un REJET.
- Comparacion de paleta en espacio Lab con metrica CIEDE2000 y umbral configurable.
- Estimacion heuristica de proporciones cabeza/silueta frente a valores canonicos de la carta grafica.
- Pre-filtro de similitud visual mediante embeddings DINOv2-small en ONNX sobre CPU.
- Verificacion de frecuencia fundamental mediana en audio para validar la voz master.
- Ejecucion completamente local y offline tras la instalacion de dependencias.
- No dispone de generacion de texto, codigo, razonamiento, tool calling, agentes ni capacidades multilingues mas alla del frances.

## Casos de uso

- Control de calidad en pipelines de generacion de imagenes: antes de publicar un lote generado con ComfyUI, LTX o Blender, la puerta filtra las imagenes que no respetan la paleta y las proporciones del personaje, reduciendo la revision manual de 50 imagenes a solo las que pasan.
- Integracion en CI/CD de un estudio de animacion: los codigos de salida `0`, `1` y `2` permiten abortar o marcar builds cuando un lote de assets no cumple los umbrales de fidelidad.
- Validacion de coherencia de personaje entre episodios: al fijar una referencia canonica con `--ref`, se comprueba que nuevas ilustraciones mantengan la misma gama cromatica y encuadre que la biblia de estilo.
- Revision de doblaje o locucion: el verificador de voz descarta tomas cuya frecuencia fundamental mediana cae fuera de 123-151 Hz, evitando que una voz no autorizada entre en montaje.
- Auditoria reproducible de assets: el reporte JSON completo permite archivar veredictos por imagen y reconstruir decisiones de aprobado o rechazado.
- Pre-filtrado rapido en CPU: al usar DINOv2-small en ONNX sin GPU, se puede ejecutar en estaciones de trabajo modestas o en servidores sin acelerador para descartar candidatos antes de una revision humana.
- Control de derivas en produccion 3D: el autor menciona que el repositorio hermano `gabarits-porte-3d` aplica el mismo principio al modelo 3D con umbrales propios (proporciones ≤ 3 %, rasgos ≤ 2 %).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: el pre-filtro DINOv2-small se ejecuta en ONNX sobre CPU.
- VRAM estimada: no aplica (inferencia en CPU).
- GPU recomendadas: no disponibles ni necesarias para el flujo descrito.
- Cabe en cualquier equipo consumer con Python 3 y dependencias instaladas en un entorno virtual (`python3 -m venv .venv`).
- Despliegue: scripts Python invocados directamente (`qa_gate.py`, `verifier-voix.py`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de lenguaje ni un modelo generativo, por lo que no existen alternativas directamente comparables en la misma categoria dentro de la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA generativa ni de lenguaje: no debe evaluarse como tal ni usarse para tareas de texto, codigo o razonamiento.
- La referencia canonica del personaje no se incluye en el repositorio; el usuario debe aportar su propia imagen de referencia con `--ref`, lo que condiciona la utilidad real de la herramienta.
- El pre-filtro de similitud DINOv2-small es solo orientativo; el autor indica que la paleta y las proporciones son las que deciden en diferencias finas y que la ultima palabra es humana.
- La comprobacion de proporciones es heuristica, no un ajuste geometrico robusto; puede fallar en encuadres atipicos.
- La puerta de voz asume una unica voz master con banda 123-151 Hz; no cubre variaciones intencionales de registro ni otros personajes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento comunitario.
- La licencia MIT cubre el codigo, pero el personaje Onyx y su referencia canonica siguen siendo propiedad del taller; no se concede derecho de uso sobre ellos.
- La documentacion y los mensajes estan en frances; no hay version en castellano ni en otros idiomas.
- No se proporcionan benchmarks, pruebas de rendimiento ni metricas de latencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/iamonyx/porte-fidelite
- Modelo auxiliar DINOv2-small en ONNX: `onnx-community/dinov2-small` (referenciado en la model card, sin URL directa proporcionada)
- Repositorio hermano mencionado: `gabarits-porte-3d` (sin URL directa proporcionada)
- No se han encontrado papers, blogs, demos ni otros enlaces en la informacion disponible.
